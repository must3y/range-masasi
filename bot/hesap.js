/* Sanal hesap: gerçek emir yok. Demand tamam + re-test gelince girer, manipülasyon ucuna stop, karşı kenara hedef koyar. Yalnızca kapanmış mumları işler, aynı mumu iki kez saymaz. */
const HTF=[15,30,60,240,1440],HBAS=1e4,HRISK=.01,HUCRET=.0005,HMAX=5,HMINRR=1,HKAL=3;
function hesapYeni(t){return{v:1,since:t,bal:HBAS,open:[],done:[],pas:[],cur:{},eq:[[t,HBAS]],t}}
function hesapKapat(H,p,px,t,why){const d=p.d,g=p.q*(px-p.en)*d-HUCRET*p.q*(p.en+px);H.bal+=g;H.open=H.open.filter(x=>x!==p);H.done.push({k:p.k,tf:p.tf,d,en:p.en,ex:px,sl:p.sl,tp:p.tp,t:p.t,te:t,g,R:g/p.risk,why});H.done=H.done.slice(-500);H.eq.push([t,H.bal]);H.eq=H.eq.slice(-800)}
function hesapAdim(H,B,now,eng,sec){const ev=[];
 for(const tf of HTF){const ms=tf*6e4;for(const k of Object.keys(B[tf]||{})){const all=B[tf][k].filter(x=>x[0]+ms<=now);if(all.length<60)continue;const id=k+'|'+tf,cur=H.cur[id]??H.since-ms,yeni=all.filter(x=>x[0]>cur);if(!yeni.length)continue;
  const E=new Map();for(const s of eng(all,false,tf).S)if(s.ok&&s.tz&&s.rt!=null&&all[s.rt][0]>cur&&(!sec||hesapSecici(s,tf,B[240]?.[k],all[s.rt][0])))E.set(all[s.rt][0],s);for(const x of yeni)ev.push([x[0]+ms,k,tf,x,E.get(x[0])]);H.cur[id]=yeni.at(-1)[0]}}
 ev.sort((a,b)=>a[0]-b[0]||a[2]-b[2]);
 for(const[t,k,tf,x,s]of ev){const[,o,h,l,c]=x;
  for(const p of H.open.filter(p=>p.k===k&&p.tf===tf)){const d=p.d;p.n++;
   if(d>0?l<=p.sl:h>=p.sl){hesapKapat(H,p,d>0?Math.min(o,p.sl):Math.max(o,p.sl),t,'stop');continue}
   if(d>0?h>=p.tp:l<=p.tp){hesapKapat(H,p,p.tp,t,'hedef');continue}
   p.b=(d>0?c<p.lo:c>p.hi)?p.b+1:0;if(p.b>=3)hesapKapat(H,p,c,t,'demand');else if(p.n>=400)hesapKapat(H,p,c,t,'sure')}
  if(!s)continue;const d=s.side,W=s.RH-s.RL,lim=s.eg+d*.03*W,en=d>0?Math.min(o,lim):Math.max(o,lim),r=Math.abs(en-s.stop),rr=Math.abs(s.tp-en)/r;
  const red=(en-s.stop)*d<=0?'stop':rr<HMINRR?'rr':H.open.some(p=>p.k===k)?'coin':H.open.length>=HMAX?'dolu':'';
  if(red){H.pas.push({k,tf,d,t,rr,why:red});H.pas=H.pas.slice(-30);continue}
  const q=Math.min(H.bal*HRISK/r,H.bal*HKAL/en),p={k,tf,d,en,sl:s.stop,tp:s.tp,lo:s.box.lo,hi:s.box.hi,q,risk:q*r,rr,t,n:0,b:0};H.open.push(p);
  if(d>0?l<=p.sl:h>=p.sl)hesapKapat(H,p,p.sl,t,'stop')}
 H.t=now;return H}
/* Seçici: yalnızca geniş range ve 4 saatlik son 60 mumun ucunda (altta long, üstte short) */
const HGEN={15:.03,30:.045,60:.06};
function hesapSecici(s,tf,h4,t){const g=HGEN[tf];if(!g||!h4||(s.RH-s.RL)/s.RL<=g)return false;const w=h4.filter(x=>x[0]+144e5<=t).slice(-60);if(w.length<60)return false;let H=-Infinity,L=Infinity;for(const x of w){if(x[2]>H)H=x[2];if(x[3]<L)L=x[3]}const e=s.eg+s.side*.03*(s.RH-s.RL),p=(e-L)/(H-L);return s.side>0?p<.35:p>.65}
/* Trend: günde bir kez, 30 gün önceki kapanışın üstündeyse long, altındaysa short; oynak coine az pay. */
const TCOIN='BTC ETH BNB SOL XRP ADA DOGE AVAX LINK DOT'.split(' ');
function trendYeni(t){return{v:1,since:t,bal:HBAS,pos:{},eq:[[t,HBAS]],gun:null,t}}
function trendAdim(T,B,now){const D=864e5,M={},g=new Set();for(const k of TCOIN){const m=new Map((B[k]||[]).filter(x=>x[0]+D<=now).map(x=>[x[0],x[4]]));M[k]=m;for(const d of m.keys())if(d+D>T.since&&(T.gun==null||d>T.gun))g.add(d)}
 for(const d of[...g].sort((a,b)=>a-b)){if(TCOIN.filter(k=>M[k].has(d)).length<TCOIN.length*.6)continue;
  for(const k in T.pos){const p=T.pos[k],c=M[k].get(d);if(c){T.bal+=p.q*p.d*(c-p.son);p.son=c}}
  const W={};let n=0;for(const k of TCOIN){const c=j=>M[k].get(d-j*D),R=[];let ok=c(0)&&c(30)&&c(31);for(let j=0;ok&&j<30;j++){if(!c(j)||!c(j+1))ok=false;else R.push(c(j)/c(j+1)-1)}if(!ok)continue;const m=R.reduce((a,x)=>a+x,0)/30,v=Math.sqrt(R.reduce((a,x)=>a+(x-m)**2,0)/30);if(!v)continue;n++;W[k]=(c(0)>c(30)?1:-1)*Math.min(1,.02/v)}
  const E=T.bal;let f=0;for(const k of TCOIN){const c=M[k].get(d),p=T.pos[k];if(!c)continue;const a=W[k]?W[k]/n*E:0,b=p?p.q*p.d*c:0;f+=Math.abs(a-b)*.001;if(!a){delete T.pos[k];continue}const yon=Math.sign(a);T.pos[k]={d:yon,q:Math.abs(a)/c,son:c,en:p&&p.d===yon?p.en:c,t:p&&p.d===yon?p.t:d+D}}
  T.bal-=f;T.gun=d;T.eq.push([d+D,T.bal]);T.eq=T.eq.slice(-800)}
 T.t=now;return T}
if(typeof module!=='undefined')module.exports={hesapSecici,trendYeni,trendAdim,hesapYeni,hesapAdim,HTF};
