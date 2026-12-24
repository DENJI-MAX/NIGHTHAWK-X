import argparse, json, sys
from scanner.engine import assess
def main():
    p=argparse.ArgumentParser(description="NIGHTHAWK X authorized web security assessment")
    p.add_argument("target",help="Website URL you own or are authorized to assess")
    p.add_argument("--profile",choices=["passive","safe-active"],default="passive")
    p.add_argument("--json",dest="output",help="Write JSON report to this file")
    p.add_argument("--confirm-authorized",action="store_true",help="Confirm written authorization")
    a=p.parse_args()
    if not a.confirm_authorized:
        p.error("Use --confirm-authorized only when you own the target or have written permission.")
    try: report=assess(a.target,a.profile)
    except (ValueError,Exception) as e:
        print("Assessment error:",e,file=sys.stderr);sys.exit(2)
    print(f"\nNIGHTHAWK X | {report['target']}")
    print(f"Risk: {report['overall_risk']} | Score: {report['risk_score']}/100")
    print("Findings:")
    for f in report["findings"]:
        print(f" [{f['severity']}] {f['title']} | {f['confidence']}")
        print("  Evidence:",f["evidence"])
        print("  Fix:",f["recommendation"])
    print("\nLimitations:",report["limitations"])
    if a.output:
        with open(a.output,"w",encoding="utf-8") as out: json.dump(report,out,ensure_ascii=False,indent=2)
        print("JSON report saved:",a.output)
if __name__=="__main__": main()
