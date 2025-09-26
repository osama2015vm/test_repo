from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import datetime as dt

app = FastAPI(title="Log Analyzer Demo")

class LogEntry(BaseModel):
    ts: str
    level: str
    service: str
    message: str
    context: Dict[str, Any] = {}

class AnalyzeRequest(BaseModel):
    entries: List[LogEntry]

@app.get("/health")
def health():
    return {"status": "ok", "time": dt.datetime.utcnow().isoformat() + "Z"}

@app.get("/logs/sample")
def sample_logs():
    # return a tiny sample to test your pipeline
    return {
        "entries": [
            {
                "ts": "2025-09-25T19:00:12Z",
                "level": "ERROR",
                "service": "api-gateway",
                "message": "HTTP 500 from /v1/orders",
                "context": {"status": 500, "path": "/v1/orders", "latency_ms": 1287}
            },
            {
                "ts": "2025-09-25T19:00:16Z",
                "level": "ERROR",
                "service": "orders-svc",
                "message": "Database connection pool exhausted",
                "context": {"db": "postgres", "pool": {"active": 100, "max": 100, "queued": 37}}
            }
        ]
    }

@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    # mock logic: mark errors as severity 7, warn as 4, info as 1
    findings = []
    for i, e in enumerate(req.entries):
        sev = 1
        cat = "No Issue"
        if e.level.upper() == "WARN":
            sev, cat = 4, "Performance Issue"
        if e.level.upper() == "ERROR":
            sev, cat = 7, "System Error"
            if "pool exhausted" in e.message.lower():
                cat = "Database Error"
        findings.append({
            "index": i,
            "severity": sev,
            "category": cat,
            "finding": e.message,
            "recommendation": "Review related service logs; consider rate limiting or pool tuning."
        })
    return {"count": len(findings), "findings": findings}