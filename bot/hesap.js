/* Sanal hesap: gerçek emir yok. Demand tamam + re-test gelince girer, manipülasyon ucuna stop, karşı kenara hedef koyar. Yalnızca kapanmış mumları işler, aynı mumu iki kez saymaz. */
const HTF=[15,30,60,240,1440],HBAS=1e4,HRISK=.01,HUCRET=.0005,HMAX=5,HMINRR=1,HKAL=3;
function hesapYeni(t){return{v:1,since:t,bal:HBAS,open:[],done:[],pas:[],cur:{},eq:[[t,HBAS]],t}}
function hesapKapat(H,p,px,t,why){const d=p.d,g=p.q*(px-p.en)*d-HUCRET*p.q*(p.en+px);H.bal+=g;H.open=H.open.filter(x=>x!==p);H.done.push({k:p.k,tf:p.tf,d,en:p.en,ex:px,sl:p.sl,tp:p.tp,t:p.t,te:t,g,R:g/p.risk,why,i:p.i});H.done=H.done.slice(-500);H.eq.push([t,H.bal]);H.eq=H.eq.slice(-800)}
function hesapAdim(H,B,now,eng){const ev=[];
 /* kural değişmeden önce açılan, ayrıntısı olmayan işlemler son kapanıştan kapatılır, kayıtta kalır */
 for(const p of H.open.filter(p=>!p.i)){const c=(B[p.tf]?.[p.k]||[]).filter(x=>x[0]+p.tf*6e4<=now).at(-1);if(c)hesapKapat(H,p,c[4],now,'kural')}

 for(const tf of HTF){const ms=tf*6e4;for(const k of Object.keys(B[tf]||{})){const all=B[tf][k].filter(x=>x[0]+ms<=now);if(all.length<60)continue;const id=k+'|'+tf,cur=H.cur[id]??H.since-ms,yeni=all.filter(x=>x[0]>cur);if(!yeni.length)continue;
  const E=new Map();for(const s of eng(all,false,tf).S)if((s.ts=all[s.rs]?.[0]),s.ok&&s.tz&&s.rt!=null&&all[s.rt][0]>cur)E.set(all[s.rt][0],s);for(const x of yeni)ev.push([x[0]+ms,k,tf,x,E.get(x[0])]);H.cur[id]=yeni.at(-1)[0]}}
 ev.sort((a,b)=>a[0]-b[0]||a[2]-b[2]);
 for(const[t,k,tf,x,s]of ev){const[,o,h,l,c]=x;
  for(const p of H.open.filter(p=>p.k===k&&p.tf===tf)){const d=p.d;p.n++;
   if(d>0?l<=p.sl:h>=p.sl){hesapKapat(H,p,d>0?Math.min(o,p.sl):Math.max(o,p.sl),t,'stop');continue}
   if(d>0?h>=p.tp:l<=p.tp){hesapKapat(H,p,p.tp,t,'hedef');continue}
   p.b=(d>0?c<p.lo:c>p.hi)?p.b+1:0;if(p.b>=3)hesapKapat(H,p,c,t,'demand');else if(p.n>=400)hesapKapat(H,p,c,t,'sure')}
  if(!s)continue;const d=s.side,W=s.RH-s.RL,lim=s.eg+d*.03*W,en=d>0?Math.min(o,lim):Math.max(o,lim),r=Math.abs(en-s.stop),rr=Math.abs(s.tp-en)/r;
  const red=(en-s.stop)*d<=0?'stop':rr<HMINRR?'rr':H.open.some(p=>p.k===k)?'coin':H.open.length>=HMAX?'dolu':'';
  if(red){H.pas.push({k,tf,d,t,rr,why:red});H.pas=H.pas.slice(-30);continue}
  const q=Math.min(H.bal*HRISK/r,H.bal*HKAL/en),p={k,tf,d,en,sl:s.stop,tp:s.tp,lo:s.box.lo,hi:s.box.hi,q,risk:q*r,rr,t,n:0,b:0,i:{ts:s.ts,RH:s.RH,RL:s.RL,ext:s.ext,liq:s.liq.length,out:s.out,eq:s.eqr.hold,t0:s.t,tg:s.tg,lo:s.box.lo,hi:s.box.hi}};H.open.push(p);
  if(d>0?l<=p.sl:h>=p.sl)hesapKapat(H,p,p.sl,t,'stop')}
 H.t=now;return H}
if(typeof module!=='undefined')module.exports={hesapYeni,hesapAdim,HTF};
