import socket, ipaddress
from urllib.parse import urlparse, urlunparse

def validate_target(raw):
    raw=(raw or "").strip()
    if not raw: raise ValueError("آدرس سایت را وارد کن.")
    url=raw if "://" in raw else "https://"+raw
    p=urlparse(url)
    if p.scheme not in ("http","https") or not p.hostname:
        raise ValueError("فقط URL معتبر HTTP/HTTPS پذیرفته می‌شود.")
    if p.username or p.password: raise ValueError("URL نباید اطلاعات ورود داشته باشد.")
    if p.query or p.fragment: raise ValueError("برای اسکن، query و fragment را از URL حذف کن.")
    try:
        answers=socket.getaddrinfo(p.hostname,p.port or (443 if p.scheme=="https" else 80),type=socket.SOCK_STREAM)
        ips=sorted({a[4][0] for a in answers})
    except Exception as e:
        raise ValueError("DNS مقصد قابل resolve نیست.") from e
    for value in ips:
        ip=ipaddress.ip_address(value.split("%")[0])
        if not ip.is_global:
            raise ValueError("IP خصوصی، loopback، link-local و رزروشده مجاز نیست.")
    clean=urlunparse((p.scheme,p.netloc,p.path or "/", "", "", ""))
    return clean,p.hostname,ips
