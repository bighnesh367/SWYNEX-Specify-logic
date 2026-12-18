import csv
rows=[]
src=[
"T01,0,0,0,0,0","T02,0,0,0,1,0","T03,0,0,1,0,0","T04,0,0,1,1,0",
"T05,0,1,0,0,0","T06,0,1,0,1,0","T07,0,1,1,0,0","T08,0,1,1,1,1",
"T09,1,0,0,0,0","T10,1,0,0,1,0","T11,1,0,1,0,0","T12,1,0,1,1,0",
"T13,1,1,0,0,0","T14,1,1,0,1,0","T15,1,1,1,0,0","T16,1,1,1,1,0"]
with open("practice-data.csv","w",newline="") as f:
    f.write("case_id,reset,enable,input_a,input_b,expected_output\n"+"\n".join(src)+"\n")

def compute(r,e,a,b):
    vals=[r,e,a,b]
    for v in vals:
        if v is None or str(v).strip()=="": return "INVALID","MISSING_INPUT"
    for v in vals:
        if str(v).strip() not in ("0","1"): return "INVALID","CONSTRAINT_VIOLATION"
    r,e,a,b=map(int,vals)
    return int((not r) and e and a and b),"OK"

out=[]
allpass=True
for line in src:
    cid,r,e,a,b,exp=line.split(",")
    co,st=compute(r,e,a,b)
    ok = (co==int(exp))
    allpass&=ok
    note="Reset (output forced 0)" if r=="1" else ("Active: reset=0,enable=1,A=1,B=1" if co==1 else "Output 0 (not all of enable,A,B are 1)")
    out.append([cid,r,e,a,b,exp,co,"PASS" if ok else "FAIL",note])
# synthetic
for cid,r,e,a,b,note in [("T17_SYN","0","1","","1","Synthetic: blank input_a flagged missing, NOT coerced to 0"),
                         ("T18_SYN","0","1","8","1","Synthetic: input_a=8 outside binary domain {0,1}")]:
    co,st=compute(r,e,a,b)
    out.append([cid,r,e,a,b,"",co,st,note])
with open("truth_table_working.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["case_id","reset","enable","input_a","input_b","expected_output","computed_output","validation_status","notes"]); w.writerows(out)
print("all16 pass:",allpass)
for o in out: print(o)
