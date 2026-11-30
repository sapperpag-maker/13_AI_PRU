"""Job 20: PRU 2026 classes by site x type, for Rick's Budget Book Prior cells.
Reads only Class Code, Course Code, First Date, Site, Status from sheet 'Sergio 2026'
(no personal column is read or written). Ties each type to the Course Summary Report
pasted in Class_Data.xlsx, sheet '2027 Projections'.
Usage: python build_classes_by_site_type.py <Sergio PRU Class Data.xlsx> <Class_Data.xlsx> <out.csv> <tie.txt> <detail.csv in Rick's format>"""
import sys, csv, hashlib, os, collections, datetime as dt, openpyxl

AS_OF = dt.date(2026, 11, 20)  # Class_Data.xlsx: 'Classes For Each Site as of 11/20/26'; any cut-off 11/14-11/20 gives the same counts
TYPES = {"2-Wheel": ["BRCE", "BRCEM", "BRCES", "BRCR", "BRCSA"], "3-Wheel": ["3WBRE", "3WBRM"],
         "ARC": ["ARC"], "BRC2": ["BRC2P", "BRC2W"], "Start/First Ride/IME": ["IME"]}
CODE2TYPE = {c: t for t, cs in TYPES.items() for c in cs}
SITES = {"Manassas Mall": ["MANMALL"], "Woodbridge": ["WOOD"], "Fairfax GMU": ["FAIRFAX"],
         "Manassas GMU": ["MANGMU"], "Colonial Heights": ["COLONIAL"], "Stafford": ["STAFFORD"],
         "Newport News": ["NEWPORT"], "Virginia Beach": ["VABEACH", "VABEACH2", "VABEACH3"],
         "Clarksburg": ["CLARKSBG"]}  # as in pru-planner-check\pru_goal_classes.py
CODE2SITE = {c: s for s, cs in SITES.items() for c in cs}
RICK = {"2-Wheel": 398, "3-Wheel": 54, "ARC": 1, "BRC2": 15, "Start/First Ride/IME": 28}

def took(s):  # a student with a course result: the summary's Incomplete / Failed / Passed
    return s is not None and (str(s).startswith("I-") or s == "COMPLETE")

def md5(p): return hashlib.md5(open(p, "rb").read()).hexdigest()

src, summ, out, tie, fmt = sys.argv[1:6]
wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
rows = wb["Sergio 2026"].iter_rows(values_only=True)
next(rows); next(rows); h = list(next(rows))
I = {k: h.index(k) for k in ("Class Code", "Course Code", "First Date", "Site", "Status")}
cls = {}
for r in rows:
    cc = r[I["Class Code"]]
    if not cc: continue
    key = (r[I["Course Code"]], r[I["Site"]], r[I["First Date"]].date())
    c = cls.setdefault(cc, {"key": key, "took": False})
    assert c["key"] == key, f"one class has two course/site/date: {c['key']} and {key}"  # never print a class code (M-2987)
    c["took"] |= took(r[I["Status"]])
n = collections.Counter(); m = collections.Counter(); left = collections.Counter(); unknown = []
for cc, c in cls.items():
    course, site, date = c["key"]
    if course not in CODE2TYPE or site not in CODE2SITE: unknown.append((course, site, str(date))); continue
    if date > AS_OF: left["after 11/20/26"] += 1; continue
    if not c["took"]: left["no student with a result (cancelled / no-show only)"] += 1; continue
    n[(CODE2SITE[site], CODE2TYPE[course], course)] += 1
    m[(CODE2SITE[site], course, date.month)] += 1

# the course summary, read from Class_Data.xlsx 2027 Projections
ws = openpyxl.load_workbook(summ, read_only=True, data_only=True)["2027 Projections"]
summary = {}; hdr = None
for i, r in enumerate(ws.iter_rows(min_col=7, max_col=12, values_only=True), 1):
    if r[0] and str(r[0]).startswith("Course Summary Report for Dates :01/01/26"): hdr = i
    elif hdr and r[0] == "Course Code": continue
    elif hdr and r[0] and r[1] is not None and str(r[0]) in CODE2TYPE: summary[str(r[0])] = (r[1], i)
    elif hdr and r[0] is None and r[4] == "Total For All Courses": break

with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["site", "type", "classes_2026", "course_codes"])
    for s in SITES:
        for t, cs in TYPES.items():
            w.writerow([s, t, sum(n[(s, t, c)] for c in cs), "+".join(f"{c}:{n[(s, t, c)]}" for c in cs if n[(s, t, c)])])
L = [f"source: {src}  md5 {md5(src)}  sheet 'Sergio 2026' (cols Class Code, Course Code, First Date, Site, Status)",
     f"summary: {summ}  md5 {md5(summ)}  sheet '2027 Projections' cols G:H (row given per code)",
     f"rule: one class = one Class Code; counted if First Date <= {AS_OF} and >=1 student with status I-* or COMPLETE",
     f"classes in sheet {len(cls)}; counted {sum(n.values())}; left out {dict(left)}; unknown code/site {unknown}", ""]
L.append("type | this CSV | course summary | Rick | gap (CSV - summary)")
for t, cs in TYPES.items():
    a = sum(v for k, v in n.items() if k[1] == t); b = sum(summary[c][0] for c in cs)
    L.append(f"{t} | {a} | {b} | {RICK[t]} | {a-b}")
    for c in cs:
        a2 = sum(v for k, v in n.items() if k[2] == c)
        L.append(f"   {c} | {a2} | {summary[c][0]} (row {summary[c][1]}) | | {a2-summary[c][0]}")
L.append(f"ALL | {sum(n.values())} | {sum(v[0] for v in summary.values())} | {sum(RICK.values())} | {sum(n.values())-sum(v[0] for v in summary.values())}")
open(tie, "w", encoding="utf-8").write("\n".join(L) + "\n"); print("\n".join(L))

# Rick's format (PRU FOR RICK - the format.md): year,measure,class_type,site,month,value; zero rows left out
FMT_TYPE = {"IME": "IME", **{c: t for t, cs in TYPES.items() if t != "Start/First Ride/IME" for c in cs}}
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
agg = collections.Counter()
for (s_, c, mo), v in m.items(): agg[(FMT_TYPE[c], s_, mo)] += v
with open(fmt, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["year", "measure", "class_type", "site", "month", "value"])
    for (t, s_, mo), v in sorted(agg.items(), key=lambda k: (k[0][0], k[0][1], k[0][2])):
        w.writerow([2026, "classes", t, s_, MON[mo - 1], v])
assert sum(agg.values()) == sum(n.values())
