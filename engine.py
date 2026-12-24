import uuid, time
from datetime import datetime, timezone
from .scope import validate_target
from .checks import run_checks

def assess(raw_target, profile="passive"):
    if profile not in ("passive","safe-active"):
        raise ValueError("پروفایل اسکن نامعتبر است.")
    target, host, ips = validate_target(raw_target)
    started=time.time()
    checks, findings, meta=run_checks(target,host,profile)
    rank={"Critical":0,"High":1,"Medium":2,"Low":3,"Info":4}
    findings.sort(key=lambda f:rank.get(f["severity"],5))
    counts={s:sum(f["severity"]==s for f in findings) for s in ("Critical","High","Medium","Low","Info")}
    score=min(100,counts["Critical"]*25+counts["High"]*15+counts["Medium"]*7+counts["Low"]*2)
    if counts["Critical"] or counts["High"]>=2: risk="High"
    elif counts["High"] or counts["Medium"]>=2: risk="Medium"
    elif counts["Medium"] or counts["Low"]: risk="Low"
    else: risk="No major issues observed"
    return {"scan_id":str(uuid.uuid4())[:12],"created_at":datetime.now(timezone.utc).isoformat(),
      "target":target,"host":host,"resolved_ips":ips,"profile":profile,
      "risk_score":score,"overall_risk":risk,"counts":counts,
      "checks":checks,"findings":findings,"metadata":meta,
      "duration_seconds":round(time.time()-started,2),
      "limitations":"این ابزار ارزیابی کم‌خطر است، نه جایگزین تست نفوذ دستی. عدم مشاهده مشکل به معنی امن بودن قطعی نیست. هیچ اکسپلویت، brute force، fuzzing، دورزدن ورود، ارسال فرم یا تست مخرب اجرا نمی‌شود."}
