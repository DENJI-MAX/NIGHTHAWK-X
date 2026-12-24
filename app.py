from flask import Flask, render_template, request, jsonify, send_file
from scanner.engine import assess
from scanner.storage import save_report, get_report, list_reports
from io import BytesIO
import json, os

app=Flask(__name__)
app.config["MAX_CONTENT_LENGTH"]=1024*1024

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/scan")
def scan():
    data=request.get_json(silent=True) or {}
    if data.get("authorized") is not True:
        return jsonify(error="مالکیت یا مجوز کتبی ارزیابی مقصد را تأیید کن."),403
    try:
        report=assess(data.get("target",""), data.get("profile","passive"))
        save_report(report)
        return jsonify(report)
    except ValueError as exc:
        return jsonify(error=str(exc)),400
    except Exception:
        app.logger.exception("scan error")
        return jsonify(error="اسکن کامل نشد. ورودی و اتصال مقصد را بررسی کن."),500

@app.get("/api/history")
def history():
    return jsonify(list_reports())

@app.get("/api/report/<scan_id>.json")
def download(scan_id):
    report=get_report(scan_id)
    if not report: return jsonify(error="گزارش پیدا نشد."),404
    raw=json.dumps(report,ensure_ascii=False,indent=2).encode()
    return send_file(BytesIO(raw),mimetype="application/json",as_attachment=True,
                     download_name=f"nighthawk-{scan_id}.json")

@app.get("/health")
def health(): return jsonify(status="ok",version="2.0.0")

if __name__=="__main__":
    print("NIGHTHAWK X v2 | http://127.0.0.1:5000")
    app.run(host="127.0.0.1",port=5000,debug=False)
