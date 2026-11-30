"""Job 21: the planner page that holds Rick's format. Takes the job 19 page unchanged and adds
(1) a data block src-2026 (build_2026.py's output) and (2) one button that writes Rick's two CSVs:
2026 from src-2026, 2027 from planAgg() as the plan stands (his Q6: no 2027 figure changes).
Usage: build_page.py <job19 page> <out_2026.json> <new page>"""
import sys, json, hashlib
src, data, out = sys.argv[1:4]
h = open(src, encoding="utf-8").read()
d = json.load(open(data, encoding="utf-8"))
blk = '<script type="application/json" id="src-2026">' + json.dumps({"detail": d["detail"], "byMonth": d["byMonth"]}, separators=(",", ":")) + '</script>\n'
A = '\n<script id="app-code">'
assert h.count(A) == 1; h = h.replace(A, '\n' + blk + A[1:])
S = '["src-data","src-pl","src-extra"].map('  # the page's save rebuilds itself from these blocks: carry src-2026 too
assert h.count(S) == 1; h = h.replace(S, '["src-data","src-pl","src-extra","src-2026"].map(')
JS = r'''// job 21: Rick's two CSVs (PRU FOR RICK - the format). 2026 from src-2026 (REMS classes and students, GL by site Jan-Oct, the Book Nov-Dec); 2027 from the plan as it stands
const Y26=JSON.parse(document.getElementById("src-2026").textContent);
const RTYPE=t=>t==="First Ride"?"IME":t; // one spelling both years: REMS and the GL call it IME
function rickFiles(){const A=planAgg(),V={},M=MON;
  const add=(meas,t,s,m,v)=>{if(!v)return;const k=meas+"|"+t+"|"+s+"|"+m;V[k]=(V[k]||0)+v;};
  const put=(t,s,p)=>{for(let m=0;m<12;m++){add("classes",t,s,m,p.cls[m]);add("students",t,s,m,p.n[m]);add("revenue",t,s,m,p.s[m]);add("cost_of_sale",t,s,m,p.coach[m]);}};
  A.ups.forEach(({u,p})=>put(RTYPE(u.type),u.site,p));
  A.car.forEach(({c,p})=>put(c.key,"All",p)); // ARC is planned for the company, not a site
  for(let m=0;m<12;m++)add("cost_of_sale","Range aid","All",m,A.aid[m]);
  SITES.forEach(s=>{for(let m=0;m<12;m++)add("rent","All",s,m,A.rentBy[s][m]);});
  Object.keys(V).forEach(k=>{const [meas,t,s,m]=k.split("|");if(meas!=="revenue"&&meas!=="cost_of_sale")return;const g="gross_profit|"+t+"|"+s+"|"+m;
    if(g in V)return;V[g]=(V["revenue|"+t+"|"+s+"|"+m]||0)-(V["cost_of_sale|"+t+"|"+s+"|"+m]||0);});
  const csv=r=>r.join(",")+"\r\n";
  let f1=csv(["year","measure","class_type","site","month","value"]);
  Y26.detail.forEach(r=>{f1+=csv(r);});
  Object.keys(V).sort().forEach(k=>{const [meas,t,s,m]=k.split("|");if(Math.abs(V[k])>1e-9)f1+=csv([2027,meas,t,s,M[+m],V[k]]);});
  let f2=csv(["year","month","class_fees","ldw","other","sales"]);
  Y26.byMonth.forEach(r=>{f2+=csv(r);});
  for(let m=0;m<12;m++){const c=A.core.s[m],l=A.ldw[m],o=A.other[m];f2+=csv([2027,M[m],c,l,o,c+l+o]);}
  // the P&L Rick reads must say the same: a figure typed on row 13, 16 or 72 stops the export
  const E=budget().E,want={13:m=>A.core.s[m]+A.ldw[m]+A.other[m],16:m=>A.coach[m]+A.aid[m],72:m=>A.rent[m]},bad=[];
  Object.keys(want).forEach(r=>{for(let m=0;m<12;m++)if(Math.abs(((E[r]||[])[m]||0)-want[r](m))>0.005){bad.push(r);break;}});
  return {detail:f1,byMonth:f2,bad};}
function saveText(name,text){const u=URL.createObjectURL(new Blob([text],{type:"text/csv;charset=utf-8"})),a=document.createElement("a");a.href=u;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000);}
function downloadRick(btn){const say=t=>{btn.textContent=t;setTimeout(()=>{btn.textContent="Download for Rick";},1500);};
  try{const f=rickFiles();if(f.bad.length){btn.textContent="Not downloaded: P&L row "+f.bad.join(", ")+" typed by hand";setTimeout(()=>{btn.textContent="Download for Rick";},4000);return;}saveText("PRU detail by type site month.csv",f.detail);setTimeout(()=>saveText("PRU figures by month.csv",f.byMonth),400);say("Downloaded");}catch(e){say("Not downloaded");}}
{const b=document.createElement("button");b.className="btn dl-fixed";b.dataset.dl="rick";b.style.top="58px";b.textContent="Download for Rick";b.onmousedown=e=>e.preventDefault();b.onclick=()=>downloadRick(b);document.body.appendChild(b);}
'''
B = '{const b=document.createElement("button");b.className="btn dl-fixed";b.dataset.dl="1";'
assert h.count(B) == 1; h = h.replace(B, JS + B)
X = 'getState:()=>STATE,'
assert h.count(X) == 1; h = h.replace(X, 'rickFiles,' + X)
open(out, "w", encoding="utf-8", newline="").write(h)
print(out, len(h.encode("utf-8")), hashlib.md5(h.encode("utf-8")).hexdigest())
