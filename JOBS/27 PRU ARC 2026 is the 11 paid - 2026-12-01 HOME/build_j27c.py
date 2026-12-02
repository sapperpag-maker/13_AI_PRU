"""Job 27 r2: 2026 ARC is the 10 paid and not refunded (his Q1 "all that havent got a refund"; his Q5 "Yes, 10 (Recommended)":
Manual Log Master row 899 CANCEL/REFUND out), in 2 classes (his Q6 "No, keep 2"); 2027B ARC follows (his Q3); LAWYER note N1.
Builds from the accepted job26 cf1473d3.html by exact swaps, each found the count named.
Usage: build_j27.py <job26 cf1473d3.html> <out page>"""
import sys, json, hashlib
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
src, out = sys.argv[1:3]
raw = open(src, "rb").read()
assert hashlib.md5(raw).hexdigest() == "cf1473d32858640ee419ada65bf7b2b6", "input page is not job26 cf1473d3"
t = raw.decode("utf-8")


def swap(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, f"found {c} times, wanted {n}: {old[:100]}"
    t = t.replace(old, new)


# 1. src-2026 detail: the 2026 ARC students and classes become the Manual Log's 11 paid, none refunded:
#    April 7 (class at Manassas Mall), December 4 (class at Woodbridge, the class data's December ARC class)
swap('[2026,"students","ARC","Manassas Mall","Apr",5.0]',
     '[2026,"students","ARC","Manassas Mall","Apr",6.0],[2026,"students","ARC","Manassas Mall","Dec",4.0]')
swap('[2026,"classes","ARC","Manassas Mall","Apr",1.0]',
     '[2026,"classes","ARC","Manassas Mall","Apr",1.0],[2026,"classes","ARC","Manassas Mall","Dec",1.0]')

# 2. his default plan, ARC (his Q3 "2027 follows: 2 classes, 11"): classes April 1 and December 1; students per class 7 and 4
swap('"ARC":[0,0,0,1,0,0,0,0,0,0,0,0]},"price"', '"ARC":[0,0,0,1,0,0,0,0,0,0,0,1]},"price"')
swap('"ARC":[null,null,null,5.0,null,null,null,null,null,null,null,null]},"pl"',
     '"ARC":[null,null,null,6.0,null,null,null,null,null,null,null,4.0]},"pl"')

# 3. LAWYER note N1 (verdict b6255d99): the class code is read too, to count classes
swap('sheet Sergio 2026 (Course Code, First Date, Site, Status only)',
     'sheet Sergio 2026 (Class Code to count classes, Course Code, First Date, Site, Status only)')
swap('sheet Sergio 2026, course, first date, site and status only.',
     'sheet Sergio 2026, class code (to count classes), course, first date, site and status only.')

# 4. the ARC carried line's 2026 students are the Manual Log's 11 paid, not the class data's started or complete (8):
#    its coach-rule base and its printed note then read 11 students in 2 classes
swap('const CARRIED=[{key:"ARC",cls:"ARC",range:"All Locations",label:"ARC",n:ARC_N,cls26:ARC_CLS,s26:ARC_S26}];',
     '// job 27, his Q1 "all that havent got a refund": 2026 ARC is the Manual Log\'s 10 paid and not refunded (April 6, December 4; his Q5), in 2 classes (his Q6); his Q3: 2027B follows (default plan)\n'
     'const CARRIED=[{key:"ARC",cls:"ARC",range:"All Locations",label:"ARC",n:ARC_N,cls26:ARC_CLS,s26:ARC_N}];')

# 5. job 27 r2 (blind check r1, findings 1-4): one December class, at Manassas Mall where 3 of its 4 students sat
#    (his Q6 "No, keep 2"); April 6 (his Q5); the class-date data (master26) and the budget base (r3) agree;
#    the sources note names the Manual Log for ARC
NEWMM = '"Manassas Mall|ARC":{"c":[0,0,0,1,0,0,0,0,0,0,0,1],"s":[0,0,0,6,0,0,0,0,0,0,0,4]}'
swap('"Manassas Mall|ARC":{"c":[0,0,0,1,0,0,0,0,0,0,0,0],"s":[0,0,0,7,0,0,0,0,0,0,0,0]}', NEWMM)
swap('"Manassas Mall|ARC":{"c":[0,0,0,1,0,0,0,0,0,0,0,1],"s":[0,0,0,7,0,0,0,0,0,0,0,3]}', NEWMM)
swap('"Woodbridge|ARC":{"c":[0,0,0,0,0,0,0,0,0,0,0,1],"s":[0,0,0,0,0,0,0,0,0,0,0,1]}',
     '"Woodbridge|ARC":{"c":[0,0,0,0,0,0,0,0,0,0,0,0],"s":[0,0,0,0,0,0,0,0,0,0,0,0]}', 2)
swap('{"cls":"ARC","range":"All Locations","n":{"2026":[0,0,0,7,0,0,0,0,0,0,0,4]',
     '{"cls":"ARC","range":"All Locations","n":{"2026":[0,0,0,6,0,0,0,0,0,0,0,4]')
swap('{"cls":"ARC","range":"All Locations","n":[0,0,0,7,0,0,0,0,0,0,0,4],',
     '{"cls":"ARC","range":"All Locations","n":[0,0,0,6,0,0,0,0,0,0,0,4],')
swap('Their 2026 classes and students (REMS)',
     "Their 2026 classes and students (REMS; ARC's from the Manual Log's Master sheet, paid and not refunded)")

# 6. job 27 r3 (blind check r2, findings 1-2 and slip S1; his Q7 "Yes, fix and recheck (Recommended)"):
#    the Prices tab's Manual Log 2026 class count: December ARC is one class (his Q6), so December 31 -> 30 (year 566 -> 565);
#    the class-data sentences, on screen and in Rick's download, name the ARC exception; the ARC note names his Q6
swap('"classes2026":[4,20,65,63,81,60,55,58,51,46,32,31]', '"classes2026":[4,20,65,63,81,60,55,58,51,46,32,30]')
swap('2026 classes and students are from the class data (REMS, cancelled classes out; counted',
     '2026 classes and students are from the class data (REMS, cancelled classes out; ARC from the Manual Log Master sheet, paid and not refunded; counted')
swap('"2026 classes and students are from the class data (REMS, cancelled classes out):',
     '"2026 classes and students are from the class data (REMS, cancelled classes out; ARC from the Manual Log Master sheet, paid and not refunded):')
swap('A 2026 2-Wheel, 3-Wheel, ARC or HD class is one site, course and class date;',
     'A 2026 2-Wheel, 3-Wheel, ARC or HD class is one site, course and class date (the December 27 ARC, at two sites, counts as one class at Manassas Mall, as Sergio ruled);')

data = t.encode("utf-8")
md5 = hashlib.md5(data).hexdigest()
open(out, "wb").write(data)
print("written", out, len(data), "bytes, md5", md5)
