import sqlite3, json, os
DB=os.path.join(os.path.dirname(os.path.dirname(__file__)),"nighthawk_history.sqlite3")
def connect():
    c=sqlite3.connect(DB);c.execute("CREATE TABLE IF NOT EXISTS reports (scan_id TEXT PRIMARY KEY, created_at TEXT, target TEXT, risk TEXT, data TEXT)")
    return c
def save_report(report):
    c=connect()
    c.execute("INSERT OR REPLACE INTO reports VALUES (?,?,?,?,?)",
      (report["scan_id"],report["created_at"],report["target"],report["overall_risk"],json.dumps(report,ensure_ascii=False)))
    c.commit();c.close()
def get_report(scan_id):
    c=connect();row=c.execute("SELECT data FROM reports WHERE scan_id=?",(scan_id,)).fetchone();c.close()
    return json.loads(row[0]) if row else None
def list_reports():
    c=connect();rows=c.execute("SELECT scan_id,created_at,target,risk FROM reports ORDER BY created_at DESC LIMIT 50").fetchall();c.close()
    return [dict(scan_id=x[0],created_at=x[1],target=x[2],risk=x[3]) for x in rows]
