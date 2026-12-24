import requests, ssl, socket, re
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

UA="NIGHTHAWK-X/2.0 authorized-low-impact-audit"
TIMEOUT=7
MAX_BYTES=600_000

def add(checks, findings, name, status, detail, finding=None):
    checks.append({"name":name,"status":status,"detail":str(detail)[:350]})
    if finding: findings.append(finding)

def make_finding(title,severity,confidence,impact,evidence,fix,category):
    return {"title":title,"severity":severity,"confidence":confidence,"impact":impact,
      "evidence":evidence,"recommendation":fix,"category":category,"confirmed_exploit":False}

def request_once(url,method="GET"):
    return requests.request(method,url,headers={"User-Agent":UA,"Accept":"text/html,*/*"},
        timeout=TIMEOUT,allow_redirects=False,verify=True,stream=True)

def run_checks(url,host,profile):
    checks=[]; findings=[]; meta={"technologies":[],"forms":[],"links":[]}
    parsed=urlparse(url)
    # TLS validation
    if parsed.scheme=="https":
        try:
            ctx=ssl.create_default_context()
            with socket.create_connection((host,parsed.port or 443),timeout=TIMEOUT) as sock:
                with ctx.wrap_socket(sock,server_hostname=host) as tls:
                    cert=tls.getpeercert()
                    meta["tls"]={"version":tls.version(),"cipher":tls.cipher()[0] if tls.cipher() else None,
                                 "expires":cert.get("notAfter")}
            add(checks,findings,"TLS certificate validation","PASS",meta["tls"])
        except Exception as e:
            add(checks,findings,"TLS certificate validation","FAIL",str(e),
                make_finding("TLS certificate validation failed","High","High",
                "Visitors may see certificate warnings or an untrusted connection.",
                str(e),"Use a valid certificate for the correct hostname and maintain the certificate chain.","TLS"))
    else:
        add(checks,findings,"HTTPS enforcement","FAIL","Target uses HTTP.",
            make_finding("Website uses unencrypted HTTP","High","High",
            "Traffic may be read or modified in transit.","Target URL uses http://",
            "Enable HTTPS and redirect HTTP requests to HTTPS.","Transport security"))
    # Main response, never follow redirects
    try:
        response=request_once(url)
        status=response.status_code
        headers={k.lower():v for k,v in response.headers.items()}
        body=response.raw.read(MAX_BYTES,decode_content=True)
        response.close()
        add(checks,findings,"HTTP response","PASS" if status<500 else "WARN",f"HTTP {status}")
        if response.headers.get("Location"):
            add(checks,findings,"Redirect","INFO","Redirect observed but not followed: "+response.headers["Location"][:180])
        # Headers
        tests=[
          ("Content-Security-Policy","content-security-policy","Medium","A CSP can reduce the impact of some content injection flaws.","Deploy a restrictive CSP, starting in report-only mode if needed."),
          ("Strict-Transport-Security","strict-transport-security","Medium","Browsers are not instructed to prefer HTTPS on future visits.","Configure HSTS only after HTTPS is fully deployed."),
          ("X-Content-Type-Options","x-content-type-options","Low","MIME sniffing protections were not observed.","Set X-Content-Type-Options: nosniff."),
          ("Referrer-Policy","referrer-policy","Low","Referrer information may be disclosed more broadly than intended.","Set a privacy-conscious Referrer-Policy."),
          ("Permissions-Policy","permissions-policy","Low","Browser capabilities are not explicitly restricted.","Disable browser features the application does not need."),
          ("Cross-Origin-Opener-Policy","cross-origin-opener-policy","Info","COOP was not observed.","Evaluate COOP based on application compatibility.")
        ]
        for label,key,sev,impact,fix in tests:
            if key not in headers:
                add(checks,findings,label,"WARN","Header not observed.",
                    make_finding("Missing "+label,sev,"Medium",impact,
                    f"{label} absent from inspected response.",fix,"HTTP headers"))
            else: add(checks,findings,label,"PASS","Present")
        # banner
        banner="; ".join(x for x in [("Server: "+headers["server"]) if headers.get("server") else "",
                                      ("X-Powered-By: "+headers["x-powered-by"]) if headers.get("x-powered-by") else ""] if x)
        if banner:
            meta["technologies"].append(banner)
            add(checks,findings,"Technology banner","WARN",banner,
                make_finding("Technology banner disclosure","Info","High",
                "Version and product banners may help fingerprint the stack, but do not prove a vulnerability.",
                banner,"Remove unnecessary product/version headers.","Information disclosure"))
        # Cookie attributes
        cookie_list=response.headers.get("Set-Cookie")
        if cookie_list:
            low=cookie_list.lower()
            missing=[x for x in ("Secure","HttpOnly","SameSite") if x.lower() not in low]
            if missing:
                add(checks,findings,"Cookie attributes","WARN","Potentially missing: "+", ".join(missing),
                    make_finding("Cookie security attributes need review","Low","Medium",
                    "Depending on cookie purpose, missing attributes can increase session exposure.",
                    "Set-Cookie response does not show all common attributes.",
                    "Use Secure, HttpOnly where appropriate, and a suitable SameSite policy.","Cookies"))
            else: add(checks,findings,"Cookie attributes","PASS","Common attributes observed")
        # HTML review
        if "html" in headers.get("content-type","") or b"<html" in body[:2000].lower():
            soup=BeautifulSoup(body,"html.parser")
            for form in soup.find_all("form")[:40]:
                action=urljoin(url,form.get("action") or url)
                meta["forms"].append({"method":(form.get("method") or "get").upper(),"action":action,
                    "input_count":len(form.find_all(["input","textarea","select"]))})
                if parsed.scheme=="https" and urlparse(action).scheme=="http":
                    add(checks,findings,"Mixed-content form action","FAIL",action,
                        make_finding("Form submits to HTTP","High","High",
                        "Form values may be transmitted without encryption.",action,
                        "Change the form action to HTTPS and validate the submission flow.","Forms"))
            for a in soup.find_all("a",href=True):
                dest=urljoin(url,a["href"])
                if urlparse(dest).hostname==host and dest not in meta["links"] and len(meta["links"])<30:
                    meta["links"].append(dest)
            add(checks,findings,"HTML inspection","PASS",
                f"Inspected markup only; {len(meta['forms'])} forms and {len(meta['links'])} same-host links observed. No forms submitted.")
            # Mixed content
            if parsed.scheme=="https":
                mixed=[]
                for tag,attr in (("script","src"),("img","src"),("iframe","src"),("link","href")):
                    for el in soup.find_all(tag):
                        val=el.get(attr,"")
                        if val.startswith("http://"): mixed.append(val[:150])
                if mixed:
                    add(checks,findings,"Mixed content references","WARN",f"{len(mixed)} HTTP resource(s) found.",
                        make_finding("HTTP resources referenced by HTTPS page","Medium","High",
                        "Unencrypted resources may be modified in transit and can weaken page security.",
                        "; ".join(mixed[:5]),"Serve all page resources over HTTPS.","Mixed content"))
        else: add(checks,findings,"HTML inspection","INFO","Response not recognized as HTML.")
    except requests.exceptions.SSLError as e:
        add(checks,findings,"HTTP/TLS request","FAIL",str(e)[:200])
    except requests.exceptions.RequestException as e:
        add(checks,findings,"HTTP request","FAIL",str(e)[:200])
    # Small, fixed well-known checks
    for path,name in (("/robots.txt","robots.txt"),("/.well-known/security.txt","security.txt")):
        try:
            r=request_once(urljoin(url,path))
            code=r.status_code;r.close()
            add(checks,findings,name,"INFO",f"HTTP {code}; content not analyzed.")
        except requests.exceptions.RequestException:
            add(checks,findings,name,"INFO","Could not retrieve.")
    if profile=="safe-active":
        # Safe methods only. No TRACE, form submissions, payloads, or mutation.
        try:
            r=request_once(url,"OPTIONS"); allow=r.headers.get("Allow","not disclosed");r.close()
            add(checks,findings,"HTTP OPTIONS","INFO",f"Allow: {allow}")
        except requests.exceptions.RequestException as e:
            add(checks,findings,"HTTP OPTIONS","INFO",str(e)[:160])
    return checks,findings,meta
