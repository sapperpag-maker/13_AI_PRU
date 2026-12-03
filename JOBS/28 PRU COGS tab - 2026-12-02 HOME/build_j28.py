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
data = {"months": 10,
        "actual": {"coach": grp["coach"], "ldw": grp["ldw"][UNP], "rent": grp["rent"]},
        "below": G["below"], "coaches26": two,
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
function cogs26Units(){const NA=COGS26.months,o={};SITES.forEach(s=>{o[s]={cls:0,n:0};});
  J21D.forEach(x=>{if(x[0]!==2026||MON.indexOf(x[4])<0||MON.indexOf(x[4])>=NA)return;const s=SITES.find(q=>SITE_RANGE[q]===J21R(x));if(!s)return;if(x[1]==="classes")o[s].cls+=x[5];else if(x[1]==="students")o[s].n+=x[5];});
  return o;}
function renderCOGS(){
  const box=el("div"),D=cogsData(),NA=D.NA,agg=planAgg(),G=gpBlocks(agg),U=cogs26Units(),K2=COGS26.coaches26;
  const c27=MON.map((_,m)=>agg.coach[m]+agg.aid[m]),r27=agg.rent.slice(),t27=MON.map((_,m)=>c27[m]+r27[m]);
  const RN=s=>SITE_RANGE[s]||s,td=v=>Math.abs(v)<0.005?'<td class="zero">–</td>':`<td>${fmtD(v)}</td>`,dc=v=>v==null?'<td class="zero">–</td>':`<td>${"$"+RH(v,2).toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})}</td>`;
  const tr=(l,a,tot)=>`<tr class="${tot?"tot":""}"><td>${esc(l)}</td>${a.map(td).join("")}${td(sum(a))}</tr>`;
  const head=y=>`<thead><tr><th>${y}</th>${MON.map(m=>`<th>${m}</th>`).join("")}<th>Year</th></tr>${y==="2026"?`<tr><th></th>${MON.map((_,m)=>`<th class="zero">${m<NA?"actual":"forecast"}</th>`).join("")}<th></th></tr>`:""}</thead>`;
  const k=el("div",{class:"kpis"}),kp=(l,v,d)=>`<div class="kpi"><div class="l">${l}</div><div class="v">${fmtD(v)}</div><div class="d">${d}</div></div>`;
  k.innerHTML=kp("Cost of goods sold 2026",sum(D.total),"actual Jan-Oct, forecast Nov-Dec")+kp("Cost of goods sold 2027B",sum(t27),"coaches and rent, from the plan")+kp("Coach cost 2026",sum(D.coachAll),"Jan-Oct, GL")+kp("Rent 2026",sum(D.rentAll),"Jan-Oct, GL");
  box.appendChild(k);
  const c1=el("div",{class:"card"});
  c1.innerHTML=`<div class="ct">2026 by month: actual from the GL, forecast from the Book</div><div class="tw grid12"><table>${head("2026")}<tbody>
   ${tr("Coach pay",D.coachAll)}${tr("Loss Damage Waiver cost",D.ldw)}${tr("Cost of sales forecast (Book, not split)",D.cosF)}${tr("Cost of sales",D.cos,true)}
   ${tr("Range rent",D.rentAll)}${tr("Rent forecast (Book, not split)",D.rentF)}${tr("Rent",D.rent,true)}${tr("Cost of goods sold",D.total,true)}</tbody></table></div>
   <p class="note">Cost of sales and Rent each month are the Book's PRU lines; Jan-Oct equal the GL accounts below to the cent. Nov and Dec are the Book's forecast: each line's own Nov and Dec 2025 × its own Jan-Oct trend. The GL already holds November and December rent of $${RH(11614.95).toLocaleString("en-US")} and $${RH(6232.95).toLocaleString("en-US")} posted so far; the Book keeps its forecast until the month closes.</p>`;
  box.appendChild(c1);
  const byR=(title,R,un,unl,extra,tot,note)=>{const c=el("div",{class:"card"});const ks=Object.keys(R).sort((a,b)=>sum(R[b])-sum(R[a]));
    c.innerHTML=`<div class="ct">${title}</div><div class="tw grid12"><table>${head("2026")}<tbody>${ks.map(s=>tr(RN(s),R[s])).join("")}${tr(unl,un)}${extra.map(([l,a])=>tr(l,a)).join("")}${tr("Total",tot,true)}</tbody></table></div><p class="note">${note}</p>`;return c;};
  box.appendChild(byR("Coach pay by range, 2026",D.coachR,D.coachU,UNP+" (BRC2, HD Academy, Other, Cancellations)",[["Loss Damage Waiver cost",D.ldw],["Forecast (Book), not placed on a range",D.cosF]],D.cos,
    "Each range's coach pay is its own GL accounts: Two Wheel BRC (660xx), Three Wheel BRC (661xx) and ARC (662xx), the last two digits naming the range in Rick's account map. BRC2 (66300), HD Academy (66400), Other (66450) and Cancellations (66600) name no range and are shown as they are, never spread."));
  box.appendChild(byR("Range rent by range, 2026",D.rentR,D.rentU,"Rent-Other (78545), "+UNP.toLowerCase(),[["Forecast (Book), not placed on a range",D.rentF]],D.rent,
    "Each range's rent is its own GL rent account (785xx). The GL has no storage account: storage is paid inside these accounts and Rent-Other."));
  const st=el("div",{class:"card"});const SR=SITES.filter(s=>storageOf(s));
  st.innerHTML=`<div class="ct">Storage, from the rent schedule (memo)</div><div class="tw"><table><thead><tr><th>Range</th><th>Storage a year</th></tr></thead><tbody>${SR.map(s=>`<tr><td>${esc(RN(s))}</td>${td(storageOf(s))}</tr>`).join("")}<tr class="tot"><td>Total</td>${td(sum(SR.map(storageOf)))}</tr></tbody></table></div>
   <p class="note">Storage fees from the V3 log, sheet 26 Rent Schedule (${esc(R3.srcLog||EXTRA.srcLog||"")}). Not a GL account and not added again: it is inside the rent above.</p>`;
  box.appendChild(st);
  const pc=el("div",{class:"card"}),pr=SITES.map(s=>{const c=(D.coachR[s]?sum(D.coachR[s]):0),r=(D.rentR[s]?sum(D.rentR[s]):0),u=U[s];return {s,c,r,cls:u.cls,n:u.n};}).sort((a,b)=>(b.c+b.r)-(a.c+a.r));
  pc.innerHTML=`<div class="ct">Cost per class and per student by range, 2026 Jan-Oct</div><div class="tw"><table><thead><tr><th>Range</th><th>Coach pay</th><th>Rent</th><th>Classes</th><th>Students</th><th>Coach per class</th><th>Rent per class</th><th>Cost per class</th><th>Cost per student</th></tr></thead><tbody>
   ${pr.map(x=>`<tr><td>${esc(RN(x.s))}</td>${td(x.c)}${td(x.r)}<td>${fmtK(x.cls)}</td><td>${fmtN(x.n)}</td>${dc(x.cls?x.c/x.cls:null)}${dc(x.cls?x.r/x.cls:null)}${dc(x.cls?(x.c+x.r)/x.cls:null)}${dc(x.n?(x.c+x.r)/x.n:null)}</tr>`).join("")}</tbody></table></div>
   <p class="note">Coach pay and rent: the range's GL accounts, Jan-Oct. Classes and students: Rick's 2026 detail by site (2-Wheel, 3-Wheel, BRC2 and First Ride), Jan-Oct, as on 2027 Goals. Costs not placed on a range are left out here.</p>`;
  box.appendChild(pc);
  const bl=el("div",{class:"card"}),B=COGS26.below,bt=MON.map((_,m)=>sum(Object.values(B).map(a=>m<NA?a[m]:0)));
  bl.innerHTML=`<div class="ct">Coach-related pay outside cost of goods sold, 2026</div><div class="tw grid12"><table>${head("2026")}<tbody>${tr("QA pay (72210)",MON.map((_,m)=>m<NA?B["72210"][m]:0))}${tr("Site manager pay (72300)",MON.map((_,m)=>m<NA?B["72300"][m]:0))}${tr("Other coach pay (72200)",MON.map((_,m)=>m<NA?B["72200"][m]:0))}${tr("Total",bt,true)}</tbody></table></div>
   <p class="note">Posted in the monthly coach payroll entry with the coach pay, but to Salaries, not to cost of goods sold, so not in the totals above. Jan-Oct only; not forecast.</p>`;
  box.appendChild(bl);
  const c7=el("div",{class:"card"});
  c7.innerHTML=`<div class="ct">2027B by month, from the plan</div><div class="tw grid12"><table>${head("2027B")}<tbody>${tr("Coach pay",c27)}${tr("Range rent",r27)}${tr("Cost of goods sold",t27,true)}</tbody></table></div>`;
  box.appendChild(c7);
  const c8=el("div",{class:"card"}),rb=G.blocks.filter(b=>b.site||b.range==="All Locations").map(b=>({b,c:sum(b.coach),r:sum(b.rent),cls:sum(plan27Series(b.range,"All","c")),n:sum(plan27Series(b.range,"All","n")),k:b.site?K2[b.site]:null}));
  c8.innerHTML=`<div class="ct">2027B by range, with 2026's classes over 6 students by coaches named</div><div class="tw"><table><thead><tr><th>Range</th><th>Coach pay 2027B</th><th>Rent 2027B</th><th>Classes 2027B</th><th>Students 2027B</th><th>Cost per class</th><th>Cost per student</th><th>2026: one coach</th><th>2026: two or more</th></tr></thead><tbody>
   ${rb.map(x=>`<tr><td>${esc(RNAME(x.b.name))}</td>${td(x.c)}${td(x.r)}<td>${fmtK(x.cls)}</td><td>${fmtN(x.n)}</td>${dc(x.cls?(x.c+x.r)/x.cls:null)}${dc(x.n?(x.c+x.r)/x.n:null)}<td>${x.k?fmtN(x.k.one):"–"}</td><td>${x.k?fmtN(x.k.two):"–"}</td></tr>`).join("")}
   <tr class="tot"><td>Total</td>${td(sum(c27))}${td(sum(r27))}<td>${fmtK(sum(agg.cls))}</td><td>${fmtN(sum(agg.core.n))}</td>${dc(sum(agg.cls)?sum(t27)/sum(agg.cls):null)}${dc(sum(agg.core.n)?sum(t27)/sum(agg.core.n):null)}<td>${fmtN(sum(Object.values(K2).map(x=>x.one)))}</td><td>${fmtN(sum(Object.values(K2).map(x=>x.two)))}</td></tr></tbody></table></div>
   <p class="note">2027B coach pay and rent are the planner's own, as on 2027 Goals (his Q18: the planner's cost is kept). The plan carries no Loss Damage Waiver cost in 2027B; 2026 holds $${fmtN(RH(sum(D.ldw)))} of it, Jan-Oct. 2026 coaches: the class data, sheet Sergio 2026, each class over 6 students that sat, counted by the different coaches named on its students; a second coach who signed no student does not show.</p>`;
  box.appendChild(c8);
  const S=COGS26.src;
  box.appendChild(el("p",{class:"note"},`Sources. GL: ${esc(S.gl)} (md5 ${S.gl_md5}), store PowerU, accounts ending -30, 2026 dates. Account names and ranges: ${esc(S.map)} (md5 ${S.map_md5}). Book: the budget book's 2026 rows 16 (Cost of Sales) and 17 (Rent), whose months equal Book 02 round 24, sheet PRU P&L, rows 124 and 125, to the cent. Storage: V3 log, 26 Rent Schedule. Coaches named: class data (md5 ${S.cd_md5}).`));
  return box;}
'''
swap('function renderGP(){', COGS_JS + 'function renderGP(){')
# 4. the test hook
swap('window.__PRU_TEST__={gapShare26,', 'window.__PRU_TEST__={cogsData,cogs26Units,COGS26,gapShare26,')

b = t.encode("utf-8")
h = hashlib.md5(b).hexdigest()
p = os.path.join(outdir, f"job28 {h[:8]}.html")
open(p, "wb").write(b)
print("WROTE", p, len(b), h)
