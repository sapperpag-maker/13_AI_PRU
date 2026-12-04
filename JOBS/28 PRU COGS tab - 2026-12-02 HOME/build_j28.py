"""Job 28: the Cost of goods sold tab on the PRU 2027 Planner (his Q16-Q20; goal GOAL.md in this folder).
Builds from the accepted job27 0d7e6227.html by exact swaps, each found the count named; the other tabs are not touched.
Data: cogs_by_range.json (weekly GL by account and range, tied to PL PRU 10-26.csv) and coach_counts.json (class data),
both written by the programs of the same name on the bench
C:\\AI_Building\\AI_MISC\\06 Benches\\2026-12-03 PRU job 28 COGS tab - ANGIE-HOME-6ee23baf.
Usage: build_j28.py <job27 0d7e6227.html> <bench folder> <out folder>   -> writes job28 <md5 8>.html"""
import sys, os, json, hashlib
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
src, bench, outdir = sys.argv[1:4]
raw = open(src, "rb").read()
assert hashlib.md5(raw).hexdigest().startswith("0d7e6227"), "input page is not job27 0d7e6227"
t = raw.decode("utf-8")
G = json.load(open(os.path.join(bench, "cogs_by_range.json")))
K = json.load(open(os.path.join(bench, "coach_counts.json")))
assert G["gl_md5"] == "7a47228ebb3dc97ed858ef9fc2e9da32" and G["map_md5"] == "3337860a5b203b91ae9ac96cb70ec4c6"
assert K["md5"] == "281b22390a296bebefd949fb31c816ba"


def swap(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, f"found {c} times, wanted {n}: {old[:100]}"
    t = t.replace(old, new)


UNP = "Not placed on a range"
CODE = {"CLARKSBG": "Clarksburg", "COLONIAL": "Colonial Heights", "FAIRFAX": "Fairfax GMU", "MANGMU": "Manassas GMU", "MANMALL": "Manassas Mall",
        "NEWPORT": "Newport News", "STAFFORD": "Stafford", "VABEACH": "Virginia Beach", "VABEACH2": "Virginia Beach", "WOOD": "Woodbridge"}
two = {}
for code, v in K["by_site"].items():
    s = CODE[code]  # a site code with no range stops the build
    x = two.setdefault(s, {"one": 0, "two": 0, "none": 0})
    for k in x:
        x[k] += v[k]
assert sum(x["one"] for x in two.values()) == K["total"]["one"] and sum(x["two"] for x in two.values()) == K["total"]["two"]
grp = G["groups"]
# round 2, checker finding 4: coach pay by range and course, from each account's own name in Rick's map (660 Two Wheel, 661 Three Wheel, 662 ARC;
# last two digits the range, as in cogs_by_range.py), and the accounts that name no range, each by its own name
SITE = {"01": "Manassas Mall", "02": "Woodbridge", "06": "Colonial Heights", "08": "Newport News", "09": "Manassas GMU",
        "11": "Waldorf", "12": "Virginia Beach", "13": "Fairfax GMU", "14": "Stafford", "16": "Hagerstown", "18": "Clarksburg"}
CRS = {"660": "Two Wheel BRC", "661": "Three Wheel BRC", "662": "ARC"}
UNPN = {"66300": "BRC2", "66400": "HD Academy", "66450": "Other", "66600": "Cancellations"}
course, unpa = {}, {}
for a, v in G["accounts"].items():
    if a[:3] in CRS and a[3:] in SITE:
        assert v["name"].startswith({"660": "Two Wheel", "661": "Three Wheel", "662": "ARC"}[a[:3]]), (a, v["name"])
        if any(abs(x) > 0.005 for x in v["m"]):
            c = course.setdefault(SITE[a[3:]], {}).setdefault(CRS[a[:3]], [0.0] * 12)
            for i, x in enumerate(v["m"]):
                c[i] += x
    elif a in UNPN:
        unpa[UNPN[a]] = v["m"]
for s, cs in course.items():  # each range's courses add to its coach pay, every month
    assert all(abs(sum(c[i] for c in cs.values()) - grp["coach"][s][i]) < 0.005 for i in range(12)), s
assert all(abs(sum(c[i] for c in unpa.values()) - grp["coach"][UNP][i]) < 0.005 for i in range(12))
assert set(course) == {s for s in grp["coach"] if s != UNP and any(abs(x) > 0.005 for x in grp["coach"][s])}
# round 3, his Q23: Manassas Mall storage = $650 a month inside 78511-30; each Jan-Oct month must be 650 + whole $375 weekends
mm = G["accounts"]["78511"]["m"]
assert all(abs((mm[i] - 650) / 375 - round((mm[i] - 650) / 375)) < 1e-9 and mm[i] > 650 for i in range(12)), mm  # round 4, his Q24: Nov and Dec are posted too
for a, rate in (("78502", 925), ("78518", 715)):  # Woodbridge, Clarksburg: whole weekends only, no storage
    assert all(abs(x / rate - round(x / rate)) < 1e-9 for x in G["accounts"][a]["m"][:10]), a
storage = {"Manassas Mall": [650.0] * 12}  # his Q24 "Fix both, check again": Nov and Dec as posted in the GL
# round 7, LAWYER round 2 finding 1 and his answer "Fix it, then recheck (Recommended)" (LAWYER's question 30): the storage note's weekend
# rates come from the GL: each account's rate is the greatest common divisor, in cents, of its Jan-Oct months
import math
weekend = {}
for s, a, rate in (("Woodbridge", "78502", 925), ("Clarksburg", "78518", 715)):
    g = 0
    for x in G["accounts"][a]["m"][:10]:
        g = math.gcd(g, round(x * 100))
    assert g == rate * 100, (a, g)  # the check above, from the GL
    weekend[s] = g / 100
# round 5, LAWYER finding 2 and his Q29 "Take them out": the page holds Jan-Oct only (no number it does not print); Nov and Dec rent posted
# so far is kept as its two sums, printed in card 1's note
NA = 10
cut = lambda a: [round(x, 2) for x in a[:NA]]
cutd = lambda o: {k: cut(v) for k, v in o.items()}
# round 6, blind check r5 finding 3: a range row whose Jan-Oct months are all zero is left out of the page's data (the tab never prints it)
live = lambda o: {k: cut(v) for k, v in o.items() if k == UNP or any(abs(x) > 0.005 for x in v[:NA])}
rent_posted = [round(sum(v[i] for v in grp["rent"].values()), 2) for i in (10, 11)]
assert rent_posted == [11614.95, 6232.95], rent_posted
data = {"months": NA, "storage": storage, "weekend": weekend, "rentPosted": rent_posted,
        "actual": {"coach": live(grp["coach"]), "ldw": cut(grp["ldw"][UNP]), "rent": live(grp["rent"])},
        "course": {s: {n: round(sum(a[:NA]), 2) for n, a in c.items()} for s, c in course.items()},
        "unplaced": {k: round(sum(a[:NA]), 2) for k, a in unpa.items()},
        "below": cutd(G["below"]), "coaches26": two,
        "src": {"gl": G["gl"], "gl_md5": G["gl_md5"][:8], "map": G["map"], "map_md5": G["map_md5"][:8], "cd_md5": K["md5"][:8]}}
assert set(grp["ldw"]) == {UNP}
js = json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")

# 1. the data, its own script block, kept by Save plan
swap('<script type="application/json" id="src-2026">', '<script type="application/json" id="src-cogs">' + js + '</script>\n<script type="application/json" id="src-2026">')
swap('["src-data","src-pl","src-extra","src-2026"].map(', '["src-data","src-pl","src-extra","src-2026","src-cogs"].map(')
# 2. the tab
swap('const TABS=[["trends","Students and Classes"],["plan","Prices"],["gp","2027 Goals"],["inits","New initiatives"]];',
     'const TABS=[["trends","Students and Classes"],["plan","Prices"],["gp","2027 Goals"],["cogs","Cost of goods sold"],["inits","New initiatives"]];')
swap('w.appendChild(({trends:renderTrends,plan:renderPlan,inits:renderInits,gp:renderGP})[tab]());',
     'w.appendChild(({trends:renderTrends,plan:renderPlan,inits:renderInits,gp:renderGP,cogs:renderCOGS})[tab]());')
# 3. the tab's code, before renderGP
COGS_JS = r'''// job 28, his Q16 and Q17: the Cost of goods sold tab. 2026: Jan-Oct from the weekly GL, account by account (Rick's account map,
// his answers of 2026-12-03); Nov and Dec are the Book's forecast (budget book rows 16 and 17 above, = Book 02 round 24 PRU P&L rows 124 and 125).
// His Q18 "Keep the planner's cost": 2027B is the planner's own coach cost and rent. His Q19 "Schedule detail": storage is a memo from the
// V3 rent schedule, not a GL account. His Q20 "Show below COGS": the coach payroll entry's QA, site manager and 72200 lines, outside the total.
const COGS26=JSON.parse(document.getElementById("src-cogs").textContent),UNP="Not placed on a range";
function cogsData(){const Y=EXTRA.years,A=COGS26.actual,NA=COGS26.months,b16=Y[16].m26,b17=Y[17].m26;
  const act=a=>MON.map((_,m)=>m<NA?(a?a[m]:0):0),live=o=>Object.keys(o).filter(k=>k!==UNP&&Math.abs(sum(o[k].slice(0,NA)))>0.005);
  const coachR={},rentR={};live(A.coach).forEach(k=>{coachR[k]=act(A.coach[k]);});live(A.rent).forEach(k=>{rentR[k]=act(A.rent[k]);});
  const all=o=>MON.map((_,m)=>m<NA?sum(Object.values(o).map(a=>a[m])):0);
  const coachAll=all(A.coach),ldw=act(A.ldw),cosF=MON.map((_,m)=>m<NA?0:b16[m]),rentAll=all(A.rent),rentF=MON.map((_,m)=>m<NA?0:b17[m]);
  const cos=MON.map((_,m)=>coachAll[m]+ldw[m]+cosF[m]),rent=MON.map((_,m)=>rentAll[m]+rentF[m]);
  return {NA,b16,b17,coachR,coachU:act(A.coach[UNP]),coachAll,ldw,cosF,rentR,rentU:act(A.rent[UNP]),rentAll,rentF,cos,rent,total:MON.map((_,m)=>cos[m]+rent[m])};}
function cogs26Units(){const NA=COGS26.months,o={};SITES.forEach(s=>{o[s]={cls:0,n:0,bcls:0,bn:0};});
  J21D.forEach(x=>{if(x[0]!==2026||MON.indexOf(x[4])<0||MON.indexOf(x[4])>=NA)return;const s=SITES.find(q=>SITE_RANGE[q]===SITE_RANGE[x[3]]);if(!s)return;const b=x[2]==="2-Wheel"||x[2]==="3-Wheel";
    if(x[1]==="classes"){o[s].cls+=x[5];if(b)o[s].bcls+=x[5];}else if(x[1]==="students"){o[s].n+=x[5];if(b)o[s].bn+=x[5];}});
  return o;}
// His Q32 (2026-12-04) "Show cents (Recommended)": every table prints dollars and cents. The work is done in whole cents: GL months are exact
// cents and need no rounding; the Book's forecast and the plan's 2027B figures are rounded to the cent, and where that leaves a gap of a cent
// or two, the largest month or line moves by a cent so every table adds up across (months to Year) and down (lines to total).
// COGSDEV keeps the largest move, in cents. Lines missing their total by more than 12 cents stop the tab.
let COGSDEV=0;
const KC=v=>v*100,KA=a=>a.map(KC),KO=o=>Object.fromEntries(Object.entries(o).map(([k,a])=>[k,KA(a)]));
function cogsR1(v,t){const o=v.map(x=>RH(x));let d=t-sum(o);const ix=v.map((x,i)=>i).filter(i=>Math.abs(v[i])>0.005).sort((a,b)=>Math.abs(v[b])-Math.abs(v[a]));
  if(Math.abs(d)>12)throw new Error("cogsR1: lines miss their total by "+d+" cents");
  if(d&&!ix.length)throw new Error("cogsR1: nothing to nudge");let i=0;while(d){const s=Math.sign(d);o[ix[i%ix.length]]+=s;d-=s;i++;}
  v.forEach((x,k)=>{COGSDEV=Math.max(COGSDEV,Math.abs(o[k]-x));});return o;}
// cogsR2: whole-cent cells meeting both the column totals ct and the row (Year) totals rt, moving the largest cells first; loud if it cannot.
function cogsR2(M,rt,ct){if(sum(rt)!==sum(ct))throw new Error("row and column totals differ: "+sum(rt)+" / "+sum(ct));
  const o=M.map(r=>r.map(x=>RH(x))),rr=rt.map((t,i)=>t-sum(o[i])),cr=ct.map((t,j)=>t-sum(o.map(r=>r[j]))),nz=(i,j)=>Math.abs(M[i][j])>0.005,I=M.map((_,i)=>i),J=ct.map((_,j)=>j);
  let g=0;const step=()=>{if(++g>1e5)throw new Error("rounding did not settle");};
  for(const j of J){while(cr[j]){step();const s=Math.sign(cr[j]);let i=I.filter(i=>nz(i,j)&&Math.sign(rr[i])===s).sort((a,b)=>Math.abs(M[b][j])-Math.abs(M[a][j]))[0];
      if(i!==undefined){o[i][j]+=s;rr[i]-=s;cr[j]-=s;continue;}
      const j2=J.find(k=>k!==j&&Math.sign(cr[k])===-s);i=j2===undefined?undefined:I.filter(i=>nz(i,j)&&nz(i,j2)).sort((a,b)=>Math.abs(M[b][j])-Math.abs(M[a][j]))[0];
      if(i===undefined)throw new Error("no cell to nudge in column "+j);o[i][j]+=s;o[i][j2]-=s;cr[j]-=s;cr[j2]+=s;}}
  for(const i of I){while(rr[i]){step();const s=Math.sign(rr[i]),i2=I.find(k=>k!==i&&Math.sign(rr[k])===-s);
      const j=i2===undefined?undefined:J.filter(j=>nz(i,j)&&nz(i2,j)).sort((a,b)=>Math.abs(M[i][b])-Math.abs(M[i][a]))[0];
      if(j===undefined)throw new Error("no cell to nudge in row "+i);o[i][j]+=s;o[i2][j]-=s;rr[i]-=s;rr[i2]+=s;}}
  M.forEach((r,i)=>r.forEach((x,j)=>{COGSDEV=Math.max(COGSDEV,Math.abs(o[i][j]-x));}));return o;}
// cogsCols: lines L meeting the printed column totals T; each line's Year is its own true year rounded, moved largest first to meet the
// printed total's Year. A line with no other line beside it in any of its months takes the Year its months force.
function cogsCols(L,T){const nz=(a,m)=>Math.abs(a[m])>0.005,forced=L.map((a,i)=>MON.every((_,m)=>!nz(a,m)||L.every((b,k)=>k===i||!nz(b,m))));
  const fy=L.map((a,i)=>forced[i]?sum(MON.map((_,m)=>nz(a,m)?T[m]:0)):0),free=L.map((_,i)=>i).filter(i=>!forced[i]);
  const rest=sum(T)-sum(fy),ry=free.length?cogsR1(free.map(i=>sum(L[i])),rest):[];if(!free.length&&rest)throw new Error("lines cannot meet their total");
  const rt=L.map((_,i)=>forced[i]?fy[i]:ry[free.indexOf(i)]);return cogsR2(L,rt,T);}
function cogsTop(t){return cogsR1(t,RH(sum(t)));}
const fmtCents=c=>{const r=RH(c)/100;return (r<0?"-$":"$")+Math.abs(r).toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2});};
function renderCOGS(){
  const box=el("div");
  try{renderCOGSIn(box);}catch(e){box.innerHTML=`<p class="note" style="color:#e5484d;font-weight:600">This tab stopped: a table does not add up (${esc(String(e.message||e))}).</p>`;console.error("COGS tab:",e);}
  return box;}
function renderCOGSIn(box){
  COGSDEV=0;
  const D0=cogsData(),NA=D0.NA,agg=planAgg(),G=gpBlocks(agg),U=cogs26Units(),K2=COGS26.coaches26;
  const D={};for(const [k,v] of Object.entries(D0))D[k]=Array.isArray(v)?KA(v):(v&&typeof v==="object"?KO(v):v);
  const c27=MON.map((_,m)=>KC(agg.coach[m]+agg.aid[m])),r27=KA(agg.rent),t27=MON.map((_,m)=>c27[m]+r27[m]);
  const RN=s=>SITE_RANGE[s]||s,td=v=>Math.abs(v)<0.5?'<td class="zero">–</td>':`<td>${fmtCents(v)}</td>`,dc=v=>v==null?'<td class="zero">–</td>':`<td>${fmtCents(v)}</td>`;
  const tr=(l,a,tot)=>`<tr class="${tot?"tot":""}"><td>${esc(l)}</td>${a.map(td).join("")}${td(sum(a))}</tr>`;
  const head=(y,ns)=>`<thead><tr><th>${y}</th>${MON.map(m=>`<th>${m}</th>`).join("")}<th>Year</th></tr>${y==="2026"&&!ns?`<tr><th></th>${MON.map((_,m)=>`<th class="zero">${m<NA?"actual":"forecast"}</th>`).join("")}<th></th></tr>`:""}</thead>`;
  // card 1: the total first, then its two blocks, then each block's lines
  const PT=cogsTop(D.total),[Pcos,Prent]=cogsCols([D.cos,D.rent],PT),[Pcoach,Pldw,PcosF]=cogsCols([D.coachAll,D.ldw,D.cosF],Pcos),[PrentA,PrentF]=cogsCols([D.rentAll,D.rentF],Prent);
  const P27=cogsTop(t27),[Pc27,Pr27]=cogsCols([c27,r27],P27);
  const k=el("div",{class:"kpis"}),kp=(l,v,d)=>`<div class="kpi"><div class="l">${l}</div><div class="v">${fmtCents(v)}</div><div class="d">${d}</div></div>`;
  k.innerHTML=kp("Cost of goods sold 2026",sum(PT),"actual Jan-Oct, forecast Nov-Dec")+kp("Cost of goods sold 2027B",sum(P27),"coaches and rent, from the plan")+kp("Coach cost 2026",sum(Pcoach),"Jan-Oct, GL")+kp("Rent 2026",sum(PrentA),"Jan-Oct, GL");
  box.appendChild(k);
  const RP=COGS26.rentPosted,c1=el("div",{class:"card"});
  c1.innerHTML=`<div class="ct">2026 by month: actual from the GL, forecast from the Book</div><div class="tw grid12"><table>${head("2026")}<tbody>
   ${tr("Coach pay",Pcoach)}${tr("Loss Damage Waiver cost (67700)",Pldw)}${tr("Cost of sales forecast (Book, not split)",PcosF)}${tr("Cost of sales",Pcos,true)}
   ${tr("Range rent",PrentA)}${tr("Rent forecast (Book, not split)",PrentF)}${tr("Rent",Prent,true)}${tr("Cost of goods sold",PT,true)}</tbody></table></div>
   <p class="note">Cost of sales and Rent each month are the Book's PRU lines; Jan-Oct equal the GL accounts below to the cent. Nov and Dec are the Book's forecast: each line's own Nov and Dec 2025 × its own Jan-Oct trend. The GL already holds November and December rent of ${fmtCents(KC(RP[0]))} and ${fmtCents(KC(RP[1]))} posted so far; the Book keeps its forecast until the month closes. Dollars and cents: every Year is the sum of its months, every total the sum of its lines. The GL figures are exact; the Book's forecast is rounded to the cent.</p>`;
  box.appendChild(c1);
  const byR=(title,R,un,unl,colT,extra,tot,note)=>{const c=el("div",{class:"card"}),ks=Object.keys(R).sort((a,b)=>sum(R[b])-sum(R[a])),P=cogsCols(ks.map(s=>R[s]).concat([un]),colT),out={};
    ks.forEach((s,i)=>{out[s]=P[i];});out[UNP]=P[ks.length];
    c.innerHTML=`<div class="ct">${title}</div><div class="tw grid12"><table>${head("2026")}<tbody>${ks.map((s,i)=>tr(RN(s),P[i])).join("")}${tr(unl,P[ks.length])}${extra.map(([l,a])=>tr(l,a)).join("")}${tr("Total",tot,true)}</tbody></table></div><p class="note">${note}</p>`;return [c,out];};
  const [cCard,PcR]=byR("Coach pay by range, 2026",D.coachR,D.coachU,UNP+" (BRC2, HD Academy, Other, Cancellations)",Pcoach,[["Loss Damage Waiver cost (67700)",Pldw],["Forecast (Book), not placed on a range",PcosF]],Pcos,
    "Each range's coach pay is its own GL accounts: Two Wheel BRC (660xx), Three Wheel BRC (661xx) and ARC (662xx), the last two digits naming the range in Rick's account map. One exception: the map names 66009 'Manassas High Schools'; it is shown on Manassas GMU on Sergio's answer of 2026-12-03 (through Rick), the same site as its revenue account 46009. Loss Damage Waiver cost is account 67700. BRC2 (66300), HD Academy (66400), Other (66450) and Cancellations (66600) name no range and are shown as they are, never spread.");
  box.appendChild(cCard);
  // the page holds each range's course figures as Jan-Oct sums only (LAWYER finding 2: no number the tab does not print)
  const CR=COGS26.course,UA=COGS26.unplaced,CN=["Two Wheel BRC","Three Wheel BRC","ARC"],cy=a=>a?KC(a):0,cc=el("div",{class:"card"}),cks=Object.keys(CR).sort((a,b)=>sum(CN.map(n=>cy(CR[b][n])))-sum(CN.map(n=>cy(CR[a][n]))));
  if(cks.slice().sort().join("|")!==Object.keys(PcR).filter(s=>s!==UNP).sort().join("|"))throw new Error("course ranges differ from coach ranges");
  const PC={};cks.forEach(s=>{const p=cogsR1(CN.map(n=>cy(CR[s][n])),sum(PcR[s]));PC[s]={};CN.forEach((n,i)=>{PC[s][n]=p[i];});});
  const uk=Object.keys(UA),PU=cogsR1(uk.map(k=>cy(UA[k])),sum(PcR[UNP])),ctot=CN.map(n=>sum(cks.map(s=>PC[s][n])));
  cc.innerHTML=`<div class="ct">Coach pay by range and course, 2026 Jan-Oct</div><div class="tw"><table><thead><tr><th>Range</th>${CN.map(n=>`<th>${n}</th>`).join("")}<th>Total</th></tr></thead><tbody>
   ${cks.map(s=>`<tr><td>${esc(RN(s))}</td>${CN.map(n=>td(PC[s][n])).join("")}${td(sum(CN.map(n=>PC[s][n])))}</tr>`).join("")}
   <tr class="tot"><td>Ranges</td>${ctot.map(td).join("")}${td(sum(ctot))}</tr>
   ${uk.map((k,i)=>`<tr><td>${esc(k)} (${UNP.toLowerCase()})</td><td class="zero">–</td><td class="zero">–</td><td class="zero">–</td>${td(PU[i])}</tr>`).join("")}
   <tr class="tot"><td>Coach pay</td><td></td><td></td><td></td>${td(sum(ctot)+sum(PU))}</tr></tbody></table></div>
   <p class="note">Each column is the range's own GL account for that course in Rick's account map: Two Wheel BRC 660xx, Three Wheel BRC 661xx, ARC 662xx. BRC2, HD Academy, Other and Cancellations each have one account that names no range.</p>`;
  box.appendChild(cc);
  const [rCard,PrR]=byR("Range rent by range, 2026",D.rentR,D.rentU,"Rent-Other (78545), "+UNP.toLowerCase(),PrentA,[["Forecast (Book), not placed on a range",PrentF]],Prent,
    "Each range's rent is its own GL rent account (785xx). The GL has no storage account.");
  box.appendChild(rCard);
  // round 3, checker findings 1-3 and his Q23 "Yes, fix it now": storage paid in 2026 is Manassas Mall's $650 a month inside 78511 (the build
  // checks each month is $650 plus whole $375 weekends); Woodbridge and Clarksburg storage is on the plan's rate table but no 2026 payment was found.
  const st=el("div",{class:"card"}),SP=KO(COGS26.storage),SR=SITES.filter(s=>storageOf(s)||SP[s]),spm=MON.map((_,m)=>sum(Object.values(SP).map(a=>a[m])));
  st.innerHTML=`<div class="ct">Storage, 2026 (memo: inside the rent above, not added again)</div><div class="tw grid12"><table>${head("2026",true)}<tbody>${Object.keys(SP).map(s=>tr(RN(s)+", inside its rent account",SP[s])).join("")}${tr("Storage paid",spm,true)}</tbody></table></div>
   <div class="tw"><table><thead><tr><th>Range</th><th>Paid 2026 (GL)</th><th>Storage a year on the plan</th><th></th></tr></thead><tbody>${SR.map(s=>`<tr><td>${esc(RN(s))}</td>${td(SP[s]?sum(SP[s]):0)}${td(KC(storageOf(s)))}<td>${SP[s]?"paid inside its rent account":"no 2026 payment found"}</td></tr>`).join("")}</tbody></table></div>
   <p class="note">Manassas Mall: rent account 78511 carries ${fmtCents(SP["Manassas Mall"][0])} a month above its weekend rentals, matching the storage line of the V3 log's 26 Rent Schedule. Woodbridge and Clarksburg: their rent accounts hold only whole weekends (${fmtCents(KC(COGS26.weekend["Woodbridge"]))} and ${fmtCents(KC(COGS26.weekend["Clarksburg"]))}), and no 2026 ledger line names storage (Rick, 2026-12-03); their storage stands only on the plan's rate table. All 12 months are posted in the GL, Nov and Dec included; on the cards above, Nov and Dec rent is the Book's forecast, not split.</p>`;
  box.appendChild(st);
  // round 2, checker finding 5: each cost over the classes it pays for, from the printed figures above. BRC coach pay (Two and Three Wheel) over
  // 2-Wheel and 3-Wheel classes and students; rent over all the range's classes and students; ARC pay and the accounts naming no range are left out.
  const bp=s=>PC[s]?PC[s]["Two Wheel BRC"]+PC[s]["Three Wheel BRC"]:0,dv=(a,b)=>b?a/b:null,ad=(a,b)=>a==null||b==null?null:a+b;
  const pc=el("div",{class:"card"}),pr=SITES.map(s=>{const r=(PrR[s]?sum(PrR[s]):0),u=U[s],c=bp(s);return {s,c,r,u,cpc:dv(c,u.bcls),rpc:dv(r,u.cls),cps:dv(c,u.bn),rps:dv(r,u.n)};}).filter(x=>x.c||x.r||x.u.cls).sort((a,b)=>(b.c+b.r)-(a.c+a.r));
  pc.innerHTML=`<div class="ct">Cost per class and per student by range, 2026 Jan-Oct</div><div class="tw"><table><thead><tr><th>Range</th><th>BRC coach pay</th><th>BRC classes</th><th>Coach per BRC class</th><th>Rent</th><th>All classes</th><th>Rent per class</th><th>Cost per BRC class</th><th>Cost per BRC student</th></tr></thead><tbody>
   ${pr.map(x=>`<tr><td>${esc(RN(x.s))}</td>${td(x.c)}<td>${fmtK(x.u.bcls)}</td>${dc(x.cpc)}${td(x.r)}<td>${fmtK(x.u.cls)}</td>${dc(x.rpc)}${dc(ad(x.cpc,x.rpc))}${dc(ad(x.cps,x.rps))}</tr>`).join("")}</tbody></table></div>
   <p class="note">BRC coach pay is the range's Two Wheel BRC and Three Wheel BRC figures above, divided by its 2-Wheel and 3-Wheel classes (and students). Rent is the range's rent above, divided by all its classes (and students), BRC2, First Ride and ARC included, since they use the same range. Cost per BRC class = coach per BRC class + rent per class; cost per BRC student the same, per student; each to the cent. ARC pay and the coach pay naming no range (BRC2, HD Academy, Other, Cancellations) are left out. Classes and students: Rick's 2026 detail by site, Jan-Oct, as on 2027 Goals.</p>`;
  box.appendChild(pc);
  const bl=el("div",{class:"card"}),B=COGS26.below,bk=["72210","72300","72200"],bL=bk.map(a=>MON.map((_,m)=>m<NA?KC(B[a][m]):0)),PbT=cogsTop(MON.map((_,m)=>sum(bL.map(a=>a[m])))),PbL=cogsCols(bL,PbT);
  bl.innerHTML=`<div class="ct">Coach-related pay outside cost of goods sold, 2026</div><div class="tw grid12"><table>${head("2026",true)}<tbody>${tr("QA pay (72210)",PbL[0])}${tr("Site manager pay (72300)",PbL[1])}${tr("Other coach pay (72200)",PbL[2])}${tr("Total",PbT,true)}</tbody></table></div>
   <p class="note">Nov and Dec: not posted yet and not forecast. Posted in the monthly coach payroll entry with the coach pay, but to Salaries, not to cost of goods sold, so not in the totals above. Jan-Oct only; not forecast.</p>`;
  box.appendChild(bl);
  const c7=el("div",{class:"card"});
  c7.innerHTML=`<div class="ct">2027B by month, from the plan</div><div class="tw grid12"><table>${head("2027B")}<tbody>${tr("Coach pay",Pc27)}${tr("Range rent",Pr27)}${tr("Cost of goods sold",P27,true)}</tbody></table></div>`;
  box.appendChild(c7);
  const c8=el("div",{class:"card"}),rb=G.blocks.filter(b=>b.site||b.range==="All Locations").map(b=>({b,c:KC(sum(b.coach)),r:KC(sum(b.rent)),cls:sum(plan27Series(b.range,"All","c")),n:sum(plan27Series(b.range,"All","n")),k:b.site?K2[b.site]:null}));
  const Pbc=cogsR1(rb.map(x=>x.c),sum(Pc27)),Pbr=cogsR1(rb.map(x=>x.r),sum(Pr27));rb.forEach((x,i)=>{x.pc=Pbc[i];x.pr=Pbr[i];});
  const tcls=sum(rb.map(x=>x.cls)),tn=sum(rb.map(x=>x.n));
  if(Math.abs(tcls-sum(agg.cls))>0.005||Math.abs(tn-sum(agg.core.n))>0.005)throw new Error("2027B range classes or students do not add to the plan's");
  c8.innerHTML=`<div class="ct">2027B by range, with 2026's classes over 6 students by coaches named</div><div class="tw"><table><thead><tr><th>Range</th><th>Coach pay 2027B</th><th>Rent 2027B</th><th>Classes 2027B</th><th>Students 2027B</th><th>Cost per class</th><th>Cost per student</th><th>2026: one coach</th><th>2026: two or more</th><th>2026: no coach named</th></tr></thead><tbody>
   ${rb.map(x=>`<tr><td>${esc(RNAME(x.b.name))}</td>${td(x.pc)}${td(x.pr)}<td>${fmtK(x.cls)}</td><td>${fmtN(x.n)}</td>${dc(x.cls?(x.pc+x.pr)/x.cls:null)}${dc(x.n?(x.pc+x.pr)/x.n:null)}<td>${x.k?fmtN(x.k.one):"–"}</td><td>${x.k?fmtN(x.k.two):"–"}</td><td>${x.k?fmtN(x.k.none):"–"}</td></tr>`).join("")}
   <tr class="tot"><td>Total</td>${td(sum(Pc27))}${td(sum(Pr27))}<td>${fmtK(tcls)}</td><td>${fmtN(tn)}</td>${dc(tcls?sum(P27)/tcls:null)}${dc(tn?sum(P27)/tn:null)}<td>${fmtN(sum(Object.values(K2).map(x=>x.one)))}</td><td>${fmtN(sum(Object.values(K2).map(x=>x.two)))}</td><td>${fmtN(sum(Object.values(K2).map(x=>x.none)))}</td></tr></tbody></table></div>
   <p class="note">2027B coach pay and rent are the planner's own (his Q18: the planner's cost is kept), to the cent; the 2027 Goals tab shows the same figures rounded to the dollar. Where rounding to the cent leaves a cent's gap, the largest month or range moves by a cent so the tables add up. The plan carries no Loss Damage Waiver cost in 2027B; 2026 holds ${fmtCents(sum(Pldw))} of it, Jan-Oct. 2026 coaches: the class data, sheet Sergio 2026, each class over 6 students that sat, counted by the different coaches named on its students; a second coach who signed no student does not show; "no coach named" is a class with no coach on any student.</p>`;
  box.appendChild(c8);
  const S=COGS26.src;
  box.appendChild(el("p",{class:"note"},`Sources. GL: ${esc(S.gl)} (md5 ${S.gl_md5}), store PowerU, accounts ending -30, 2026 dates: coach pay 660xx, 661xx, 662xx, 66300, 66400, 66450, 66600; Loss Damage Waiver cost 67700; rent 785xx; coach-related pay: 72210, 72300, and the coach payroll entry's part of 72200. Account names and ranges: ${esc(S.map)} (md5 ${S.map_md5}). Book: the budget book's 2026 rows 16 (Cost of Sales) and 17 (Rent), whose months equal Book 02 round 24, sheet PRU P&L, rows 124 and 125, to the cent. Storage: GL account 78511 and the V3 log, sheet 26 Rent Schedule, for Manassas Mall; the planner's rate table for the plan's figures. Classes and students for cost per class: Rick's 2026 detail by site, the page's 2026 data block, from job 21's out_2026_TEST4.json (md5 3e266bdf), as on 2027 Goals. Coaches named: Sergio PRU Class Data.xlsx, sheet Sergio 2026, the job 17 copy (md5 ${S.cd_md5}), not the copy 2027 Goals counts weekends from (md5 3b6c9682); Class Code, First Date, Site, Status and the three Instructor columns only.`));
  return box;}
'''
swap('function renderGP(){', COGS_JS + 'function renderGP(){')
# 4. the test hook
swap('window.__PRU_TEST__={gapShare26,', 'window.__PRU_TEST__={cogsData,cogs26Units,COGS26,cogsR1,cogsDev:()=>COGSDEV/100,gapShare26,')

b = t.encode("utf-8")
h = hashlib.md5(b).hexdigest()
p = os.path.join(outdir, f"job28 {h[:8]}.html")
open(p, "wb").write(b)
print("WROTE", p, len(b), h)
