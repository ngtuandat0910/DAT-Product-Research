"""V4.0.1 independent execution orchestrator for an accessible trusted plugin package."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
GATEWAY = "skills/dat-report-runtime/scripts/dat_native.py"
PIN = "38808cd729ca8f3323980b1d43d2f4631490a5e5fc04af79d9a52804a76be7f3"

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def dump(path, obj):
    with Path(path).open("x", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def execute(root, out, jobs=None, report=None, inventory=None, no_pdf=False):
    root, out = Path(root).resolve(), Path(out).resolve()
    out.mkdir(exist_ok=False, parents=False)
    gateway = root / GATEWAY
    summary = {"version":"4.0.1","scope":"ACTUAL_REQUEST_INPUTS_NOT_TECHNICAL_APPROVAL","components":{}}
    parts = summary["components"]

    def blocked(reason):
        return {"status":"BLOCKED","reason":reason}

    try:
        if gateway.is_symlink() or not gateway.is_file() or digest(gateway) != PIN:
            raise ValueError("GATEWAY_MISSING_OR_HASH_MISMATCH")
        summary["gateway_sha256"] = PIN
    except (ValueError,OSError) as e:
        for name in ("engineering","coverage","validation","pdf"):
            parts[name] = blocked(str(e))
        dump(out/"execution-summary.json", summary)
        return summary

    def run(name, component, args, input_paths):
        target = out/name
        log = out/(name+".log")
        result = {"status":"BLOCKED","component":component,"input_sha256":{}}
        try:
            result["input_sha256"] = {str(Path(x).resolve()):digest(x) for x in input_paths}
            cmd = [sys.executable,"-E","-s","-X","utf8",str(gateway),"--root",str(root),"run","--component",component,"--out",str(target),*map(str,args)]
            p = subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=950 if component=="report" else 240)
            log.write_text(p.stdout+"\n"+p.stderr,encoding="utf-8")
            result.update(exit_code=p.returncode,log=log.name,log_sha256=digest(log))
            path = target/"native-result.json"
            if path.is_file():
                data = load(path)
                result.update(status=data.get("status","BLOCKED"),native_result=str(path.relative_to(out)),result_sha256=digest(path))
                if data.get("reason"):result["reason"]=data["reason"]
                if data.get("pdf"):
                    pdf=Path(data["pdf"]).resolve()
                    if pdf.is_relative_to(target.resolve()) and pdf.is_file() and digest(pdf)==data.get("pdf_sha256"):
                        result.update(pdf=str(pdf),pdf_sha256=digest(pdf))
                    else:result.update(status="BLOCKED",reason="PDF_MISSING_OR_HASH_MISMATCH")
            else:result["reason"]="NATIVE_RESULT_MISSING_SEE_LOG"
        except (OSError,ValueError,TypeError,subprocess.TimeoutExpired) as e:
            result["reason"]=type(e).__name__+": "+str(e)
        return result

    if jobs:
        try:
            rows=load(jobs)["jobs"]
            if not isinstance(rows,list) or not 0<len(rows)<=100:raise ValueError("JOBS_LIST_REQUIRED_1_TO_100")
            results=[]
            for i,j in enumerate(rows):
                prefix="engineering-%03d"%(i+1)
                try:
                    mode=j["mode"]
                    if mode not in ("normalize","compare","screen","match"):raise ValueError("INVALID_MODE")
                    rq=out/(prefix+"-request.json");dump(rq,j["request"])
                    args=["--mode",mode,"--request",rq];inputs=[rq]
                    if mode!="normalize":
                        records=out/(prefix+"-records.json");dump(records,{"records":j.get("records",[])})
                        args+=["--records",records];inputs.append(records)
                    results.append(run(prefix,"engineering",args,inputs))
                except (KeyError,TypeError,ValueError,OSError) as e:results.append(blocked("INVALID_JOB: "+str(e)))
            ok=sum(x["status"]=="EXECUTED_NOT_APPROVED" for x in results)
            parts["engineering"]={"status":"EXECUTED_NOT_APPROVED" if ok==len(results) else "PARTIAL" if ok else "BLOCKED","jobs":results}
        except (OSError,ValueError,KeyError,TypeError) as e:parts["engineering"]=blocked("INVALID_JOBS: "+str(e))
    else:parts["engineering"]=blocked("BLOCKED_INPUT: jobs.json missing")
    if report:
        args=["--report",report];inputs=[report]
        if inventory:args+=["--inventory",inventory];inputs.append(inventory)
        parts["coverage"]=run("coverage","coverage",args,inputs)
        parts["validation"]=run("validation","validation",["--report",report],[report])
        if no_pdf:parts["pdf"]={"status":"NOT_APPLICABLE","reason":"Caller explicitly disabled PDF"}
        elif parts["validation"]["status"] not in ("VALID_STRUCTURAL","VALID_WITH_GAPS"):
            parts["pdf"]=blocked("CANONICAL_VALIDATION_NOT_PASSED; repair data or use explicitly labeled DRAFT artifact fallback")
        else:parts["pdf"]=run("pdf","report",args,inputs)
    else:
        parts["coverage"]=blocked("BLOCKED_INPUT: report.json missing")
        parts["validation"]=blocked("BLOCKED_INPUT: report.json missing")
        parts["pdf"]={"status":"NOT_APPLICABLE","reason":"Caller explicitly disabled PDF"} if no_pdf else blocked("BLOCKED_INPUT: report.json missing")
    dump(out/"execution-summary.json",summary)
    return summary

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",default=ROOT);p.add_argument("--out",required=True)
    p.add_argument("--jobs");p.add_argument("--report");p.add_argument("--inventory")
    p.add_argument("--no-pdf",action="store_true")
    a=p.parse_args()
    r=execute(a.root,a.out,a.jobs,a.report,a.inventory,a.no_pdf)
    print(json.dumps(r,ensure_ascii=False,indent=2))
    return 2 if any(x["status"] in ("BLOCKED","PARTIAL","INVALID_DATA","ENGINE_REJECTED","VALIDATOR_ERROR") for x in r["components"].values()) else 0

if __name__=="__main__":raise SystemExit(main())
