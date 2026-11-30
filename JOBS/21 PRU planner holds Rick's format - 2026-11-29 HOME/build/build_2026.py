"""Job 21: PRU 2026 figures in Rick's format, for the planner to hold.
classes, students: REMS export (Sergio PRU Class Data.xlsx, sheet Sergio 2026), job 20's rule (his Q2, Q7).
revenue, cost_of_sale Jan-Oct: GL per-site accounts, PL PRU MM.26.csv column C (his Q8); 46011-30 -> Fairfax GMU (his Q9).
Nov-Dec and rent: the Book's months (book_2026.json, from Rick), site All (his Q3, Q8).
LDW 47700-30 and other 46450-30 by month: same PL CSVs, Nov-Dec from book_2026.json (his Q4).
Usage: build_2026.py <Sergio PRU Class Data.xlsx> <book_2026.json> <out.json>"""
import sys, csv, glob, os, json, collections, datetime as dt, hashlib, openpyxl
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
AS_OF = dt.date(2026, 11, 20)
CTYPE = {"BRCE":"2-Wheel","BRCEM":"2-Wheel","BRCES":"2-Wheel","BRCR":"2-Wheel","BRCSA":"2-Wheel",
         "3WBRE":"3-Wheel","3WBRM":"3-Wheel","ARC":"ARC","BRC2P":"BRC2","BRC2W":"BRC2","IME":"IME"}
CSITE = {"MANMALL":"Manassas Mall","WOOD":"Woodbridge","FAIRFAX":"Fairfax GMU","MANGMU":"Manassas GMU",
         "COLONIAL":"Colonial Heights","STAFFORD":"Stafford","NEWPORT":"Newport News","VABEACH":"Virginia Beach",
         "VABEACH2":"Virginia Beach","VABEACH3":"Virginia Beach","CLARKSBG":"Clarksburg"}
# GL site numbers (last two digits of the account): names in the PL CSVs; 11 is "Waldorf" -> Fairfax GMU (his Q9);
# 66009 is named "Manassas High Schools": taken as site 09, Manassas GMU, as its income account 46009 is.
GSITE = {"01":"Manassas Mall","02":"Woodbridge","06":"Colonial Heights","08":"Newport News","09":"Manassas GMU",
         "11":"Fairfax GMU","12":"Virginia Beach","13":"Fairfax GMU","14":"Stafford","18":"Clarksburg"}
def gl_map(a):
    n = a.split("-")[0]
    if n == "46450": return ("other",)
    if n == "47700": return ("ldw",)
    if n == "46350": return ("revenue","IME","All")
    if n == "46400": return ("revenue","HD","All")
    if n.startswith("460"): return ("revenue","2-Wheel",GSITE[n[-2:]])
    if n.startswith("461"): return ("revenue","3-Wheel",GSITE[n[-2:]])
    if n.startswith("462"): return ("revenue","BRC2",GSITE[n[-2:]])  # Advance Rider: BRC2, ARC inside (Rick's grouping 462xx)
    if n.startswith("660"): return ("cost_of_sale","2-Wheel",GSITE[n[-2:]])
    if n.startswith("661"): return ("cost_of_sale","3-Wheel",GSITE[n[-2:]])
    if n == "66201": return ("cost_of_sale","ARC","Manassas Mall")
    if n == "66300": return ("cost_of_sale","BRC2","All")
    if n == "66400": return ("cost_of_sale","HD","All")
    if n in ("66450","66600","67700"): return ("cost_of_sale","All","All")  # other, cancellations, LDW cost
    raise SystemExit(f"unmapped GL account {a}")
H = r"H:\Shared drives\Accounting\000 Financial Statements - All Stores Monthly\2026 Financial Statements All Stores"
L = r"C:\AI_Building\AI_Financials\01 Financial Statements\2026-10 Book\out\inputs"
def num(x):
    x=(x or "").replace(",","").replace("$","").strip()
    if x.startswith("(") and x.endswith(")"): x="-"+x[1:-1]
    return float(x) if x else 0.0
md5 = lambda p: hashlib.md5(open(p,"rb").read()).hexdigest()

src, bookp, outp = sys.argv[1:4]
book = json.load(open(bookp, encoding="utf-8"))
V = collections.defaultdict(float)   # (measure,type,site,month) -> value
F2 = {k: [0.0]*12 for k in ("class_fees","ldw","other")}
srcs, totals = [], {}
for m in range(10):
    mm = f"{m+1:02d}"
    fs = glob.glob(os.path.join(H,f"2026-{mm}","00 - LS CSV Reports","PL PRU*.csv")) or glob.glob(os.path.join(L,f"2026-{mm}","00 - LS CSV Reports","PL PRU*.csv"))
    assert len(fs) == 1, (mm, fs); f = fs[0]; srcs.append(f"{f} md5 {md5(f)}")
    rows = list(csv.reader(open(f, encoding="utf-8-sig", errors="replace")))
    for i, r in enumerate(rows, 1):
        if not r: continue
        if r[1:2] == ["Total PRU Sales"]: totals.setdefault("sales",[0]*10)[m] = num(r[2])
        if r[0] == "CSTSLS": totals.setdefault("cos",[0]*10)[m] = num(r[2])
        if r[0] == "78500": V[("rent","All","All",m)] += num(r[2])
        a = r[0]
        if a[:2] in ("46","47","66","67") and "-" in a:
            v = num(r[2])
            if not a.endswith("-30"): assert v == 0, (mm, i, a, v); continue
            if v == 0: continue
            g = gl_map(a)
            if g[0] in ("ldw","other"): F2[g[0]][m] += v
            else:
                V[(g[0],g[1],g[2],m)] += v
                if g[0] == "revenue": F2["class_fees"][m] += v
    assert abs(F2["class_fees"][m]+F2["ldw"][m]+F2["other"][m]-totals["sales"][m]) < 0.005, ("sales tie", mm)
    assert abs(sum(v for k,v in V.items() if k[0]=="cost_of_sale" and k[3]==m)-totals["cos"][m]) < 0.005, ("cos tie", mm)
# Nov-Dec from the Book (Rick)
for m in (10, 11):
    F2["ldw"][m] = book["ldw"][m]; F2["other"][m] = book["other"][m]
    F2["class_fees"][m] = round(book["training"][m]-book["ldw"][m]-book["other"][m], 2)
    V[("revenue","All","All",m)] += F2["class_fees"][m]
    V[("cost_of_sale","All","All",m)] += book["cos"][m]
    V[("rent","All","All",m)] += book["rent"][m]
# classes and students: REMS, job 20's rule
wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
it = wb["Sergio 2026"].iter_rows(values_only=True); next(it); next(it); h = list(next(it))
I = {k: h.index(k) for k in ("Class Code","Course Code","First Date","Site","Status")}
took = lambda s: s is not None and (str(s).startswith("I-") or s == "COMPLETE")
cls = {}
for r in it:
    cc = r[I["Class Code"]]
    if not cc: continue
    c = cls.setdefault(cc, {"k": (r[I["Course Code"]], r[I["Site"]], r[I["First Date"]].date()), "n": 0})
    c["n"] += took(r[I["Status"]])
for c in cls.values():
    course, site, d = c["k"]
    if course not in CTYPE or site not in CSITE or d > AS_OF or c["n"] == 0: continue
    V[("classes",CTYPE[course],CSITE[site],d.month-1)] += 1
    V[("students",CTYPE[course],CSITE[site],d.month-1)] += c["n"]
# gross profit per (type,site,month)
keys = {(k[1],k[2],k[3]) for k in V if k[0] in ("revenue","cost_of_sale")}
for t,s,m in keys: V[("gross_profit",t,s,m)] = V.get(("revenue",t,s,m),0.0) - V.get(("cost_of_sale",t,s,m),0.0)
rows = [[2026, k[0], k[1], k[2], MON[k[3]], round(v, 6)] for k, v in sorted(V.items(), key=lambda kv: (kv[0][0],kv[0][1],kv[0][2],kv[0][3])) if abs(v) > 1e-9]
f2 = [[2026, MON[m], round(F2["class_fees"][m],2), round(F2["ldw"][m],2), round(F2["other"][m],2),
       round(F2["class_fees"][m]+F2["ldw"][m]+F2["other"][m],2)] for m in range(12)]
for m in range(12): assert abs(f2[m][5]-book["training"][m]) < 0.005, ("training tie", MON[m], f2[m][5], book["training"][m])
json.dump({"detail": rows, "byMonth": f2, "sources": {"rems": f"{src} md5 {md5(src)}", "gl": srcs, "book": bookp}}, open(outp,"w",encoding="utf-8"))
tot = collections.Counter()
for r in rows: tot[(r[1], r[2])] += r[5]
print(len(rows), "detail rows;", {k: round(v,2) for k, v in sorted(tot.items())})
print("sales", round(sum(x[5] for x in f2),2), "class_fees", round(sum(x[2] for x in f2),2))
