/* Range motoru: kenarlar iğneye değil mum gövdelerine oturur; deviasyon, kazanım, re-test izlenir. b: [zaman,açılış,yüksek,düşük,kapanış]; son mum açık olabilir */
/* aranan range uzunlukları, %10 arayla */const LEN=[430,390,354,322,293,266,242,220,200,182,165,150,137,124,113,103,94,85,77,70,64,58,53,48],DEVMIN=.05,DEVMAX=.5,DEVBARS=48,RUN=240,REAL=.15,LINGER=3;
function touches(b,r,from,to,side){const W=r.RH-r.RL,T=[];let on=false,best=null;for(let j=from;j<=to;j++){const x=side>0?b[j][2]-r.RH:r.RL-b[j][3],back=side>0?r.RH-b[j][3]:b[j][2]-r.RL;if(x>=-.1*W){if(!on){on=true;best={j,x};T.push(best)}else if(x>best.x){best.j=j;best.x=x}}else if(back>=.35*W)on=false}return T.map(t=>t.j)}
/* açık likidite: sonraki hiçbir mum temasın ucunu aşmamış olmalı; aşıldıysa o likidite alınmıştır */
function openT(b,T,to,side){const o=[];let m=-Infinity,k=T.length-1;for(let j=to;j>=0&&k>=0;j--){const v=side>0?b[j][2]:-b[j][3];if(j===T[k]){if(v>=m)o.unshift(j);k--}if(v>m)m=v}return o}
function eqReact(b,r,from,to){const W=r.RH-r.RL,E=(r.RH+r.RL)/2;let side=0,inb=false,hold=0,cross=0;for(let j=from;j<=to;j++){const[,,h,l,c]=b[j],d=(c-E)/W,t=h>=E-.05*W&&l<=E+.05*W;if(t&&side)inb=true;if(Math.abs(d)>=.15){const s=Math.sign(d);if(side&&inb){if(s===side)hold++;else cross++}else if(side&&s!==side)cross++;side=s;inb=false}}return{hold,cross}}
/* temiz range: iki kenarda da zamana yayılmış, uçları hizalı temaslar, çalışan EQ, tek dev mumla oluşmamış */
function kalite(b,r,e,A,B,q){const W=r.RH-r.RL,n=e-r.s+1;A=A||touches(b,r,r.s,e,1);B=B||touches(b,r,r.s,e,-1);q=q||eqReact(b,r,r.s,e);const yay=T=>T.length>1?(T.at(-1)-T[0])/n:0,sp=(T,d)=>{const u=T.map(j=>d>0?b[j][2]:-b[j][3]).sort((x,y)=>y-x);return u.length>1?(u[0]-u[1])/W:9};let g=0;for(let j=r.s;j<=e;j++)g=Math.max(g,Math.abs(b[j][4]-b[j][1])/W);
 const y=Math.min(yay(A),yay(B)),h=Math.max(sp(A,1),sp(B,-1));return{y,h,g,ok:y>=.25&&g<=.65,temiz:y>=.25&&h<=.16&&g<=.5&&q.hold>=2}}
/* Senin etiketlerinden: fiyat EQ'yu sık kesmeli, iki kenar arasında gidip gelmeli, bir yarıdan ötekine kaymamalı */
function goz(b,s,m,H,L){const W=H-L,N=m-s,E=(H+L)/2;let k=0,l='',eq=0,p=0,a=0,z=0;const y=N>>1;for(let j=s;j<m;j++){const[,,h,d,c]=b[j];let q=h>=H-.15*W?'H':'';if(d<=L+.15*W&&(!q||l==='H'))q='L';if(q&&q!==l){k++;l=q}const g=Math.sign(c-E);if(g&&p&&g!==p)eq++;if(g)p=g;j-s<y?a+=c:z+=c}return{k,eq,kay:Math.abs(z/(N-y)-a/y)/W}}
const gozOk=g=>g.eq>=9&&g.kay<=.15&&g.k>=4;
function findRange(b,i,from,MINW,MAXW){let top=null,sc=-1,jj=i+1,H=-Infinity,L=Infinity,hi=0,li=0,tp=0;const ust=[0];
 /* kısadan uzuna: tepe, dip ve toplam tek geçişte büyür */
 for(let q0=LEN.length-1;q0>=0;q0--){const n=LEN[q0],s=i-n+1;if(s<from)break;
  while(jj>s){jj--;const u=Math.max(b[jj][1],b[jj][4]),d=Math.min(b[jj][1],b[jj][4]);if(u>=H){H=u;hi=jj}if(d<=L){L=d;li=jj}tp+=b[jj][4];ust[i-jj+1]=tp}
  const W=H-L,w=W/L;if(w>MAXW)break;if(w<MINW||hi>i-4||li>i-4)continue;const p=(b[i][4]-L)/W;if(p<.05||p>.95)continue;
  {const h=n>>1,z=ust[h]/h,a=(tp-ust[h])/(n-h);if(Math.abs(a-z)>.2*W)continue}const r={s,i,RH:H,RL:L},A=touches(b,r,s,i,1),B=touches(b,r,s,i,-1);if(A.length<2||B.length<2||Math.max(A[0],B[0])>s+n*.6)continue;
  let k=0,q=0;for(const j of[...A.map(x=>[x,1]),...B.map(x=>[x,-1])].sort((x,y)=>x[0]-y[0]))if(j[1]!==q){q=j[1];k++}if(k<3)continue;
  const m=(s+i)>>1;let a=0,z=0;for(let j=s;j<=i;j++)j<=m?a+=b[j][4]:z+=b[j][4];if(Math.abs(a/(m-s+1)-z/(i-m))>.35*W)continue;const q2=eqReact(b,r,s,i),kl=kalite(b,r,i,A,B,q2);if(!kl.ok)continue;const gz=goz(b,s,i+1,H,L);if(!gozOk(gz))continue;r.tz=kl.temiz;r.sc=.06*Math.min(gz.eq,30)+.4*Math.min(gz.k,8)+Math.min(A.length,3)+Math.min(B.length,3)+.5*Math.min(q2.hold,2)+n/384+(kl.temiz?2:0);if(r.sc>sc){sc=r.sc;top=r}}
 return top}
/* demand kutusu: kenar kırılmadan önceki son ters salınım. Altta: son tepe ile ondan önceki dip; üstte aynası */
function zone(b,r,i,side){const W=r.RH-r.RL,h=j=>side>0?b[j][2]:-b[j][3],l=j=>side>0?b[j][3]:-b[j][2],E=side>0?r.RL:-r.RH,lo=Math.max(r.s+3,i-60);
 for(let p=i-1;p>lo;p--){if(!(h(p)>=h(p-1)&&h(p)>=h(p-2)&&h(p)>=h(p+1)&&(p+2>i||h(p)>=h(p+2))))continue;const T=h(p);if(T>E+.45*W)break;if(T<E+.06*W)continue;
  let q=p,m=l(p);for(let j=p-1;j>=Math.max(lo-3,p-30);j--){if(l(j)<m){m=l(j);q=j}else if(h(j)>T||j<q-3)break}
  m=Math.max(m,E);if(T-m<.04*W)m=T-.04*W;const e=side>0?[m,T]:[-T,-m];return{lo:e[0],hi:e[1],i:q}}
 for(let p=i-1;p>=Math.max(r.s+1,i-14);p--){const o=b[p][1],c=b[p][4];if(side>0?c<=o:c>=o)continue;let T=h(p),m=Math.max(l(p),E);if(T<E+.06*W||T>E+.45*W)continue;if(T-m<.04*W)m=T-.04*W;if(T-m>.35*W)continue;const e=side>0?[m,T]:[-T,-m];return{lo:e[0],hi:e[1],i:p,mum:1}}
 /* yapı yok: demand yok, kurulum geçersiz */const a=.03*W,z=.15*W;return side>0?{lo:r.RL+a,hi:r.RL+z,i:i-3,oto:1}:{lo:r.RH-z,hi:r.RH-a,i:i-3,oto:1}}
function engine(b,lastOpen=true,tf=30){const MINW={5:.006,15:.009,30:.012,60:.015,240:.03,1440:.06}[tf]||.012,MAXW={5:.08,15:.12,30:.16,60:.22,240:.4,1440:.8}[tf]||.16;const n=b.length,R=[],S=[];let r=null,free=0,hold=0,st='yok',c=null;
 const drop=(i,why)=>{r.e=i;r.end=why;r=null;c=null;st='yok';free=0;hold=i+1},iptal=(i,why)=>{c.st='iptal';c.why=why;c.ti=i;c.te=b[i][0];drop(i,'iptal');hold=i+8};
 for(let i=40;i<n;i++){const[,,h,l,cl]=b[i],done=!(lastOpen&&i===n-1);
  if(!r){if(!done)break;if(i<hold)continue;const f=findRange(b,i,free,MINW,MAXW);if(f){r=f;R.push(r);st='range'}continue}
  if(st==='range'&&done&&(i-r.i)%4===0&&i>r.i){const f=findRange(b,i,0,MINW,MAXW);if(f&&(f.sc>r.sc&&f.RH-f.RL>=1.2*(r.RH-r.RL)||f.s!==r.s&&puan(b,f.s,i+1,f.RH,f.RL).t>=puan(b,r.s,i+1,r.RH,r.RL).t+15)){r.e=i;r.end='buyudu';r=f;R.push(r)}}
  const W=r.RH-r.RL;
  if(st==='range'){const d=r.RL-l>DEVMIN*W?1:h-r.RH>DEVMIN*W?-1:0;if(d){c={side:d,i,t:b[i][0],ext:d>0?l:h,RH:r.RH,RL:r.RL,tz:!!r.tz,rs:r.s,st:'dev',out:0};const A=Math.max(r.s,(d>0?r.swH:r.swL)??0);c.liq=openT(b,touches(b,r,A,i-1,d),i-1,d);c.own=touches(b,r,r.s,i-1,-d);c.eqr=eqReact(b,r,r.s,i-1);c.gz=goz(b,r.s,i,r.RH,r.RL);c.box=zone(b,r,i,d);c.ok=c.liq.length>=2&&gozOk(c.gz)&&!c.box.oto;c.tz=true;S.push(c);st='dev'}else if(done&&i-r.i>RUN*2){drop(i,'eskidi');continue}else continue}
  if(st==='dev'){if(done&&(c.side>0?cl<r.RL:cl>r.RH))c.out++;c.ext=c.side>0?Math.min(c.ext,l):Math.max(c.ext,h);const depth=(c.side>0?r.RL-c.ext:c.ext-r.RH)/W,inside=c.side>0?cl>r.RL:cl<r.RH;
   if(depth>DEVMAX||(done&&!inside&&i-c.i>=DEVBARS)){c.st='bozuldu';c.why=depth>DEVMAX?'sinir':'sure';c.ti=i;c.te=b[i][0];drop(i,'bozuldu');continue}
   if(done&&inside){if(depth<REAL||!c.out||!c.ok){c.st='temas';c.ti=i;c.te=b[i][0];c=null;st='range';continue}if(c.side>0)r.swL=i+1;else r.swH=i+1;c.back=0;c.st='ic';c.g0=i;c.stop=c.ext;c.tp=c.side>0?r.RH:r.RL;c.eg=c.side>0?c.box.hi:c.box.lo;c.far=0;st='ic'}else continue}
  if(st==='ic'){if(c.side>0?l<c.stop:h>c.stop){iptal(i,'uc');continue}if(done&&i>c.g0&&(c.side>0?cl<r.RL:cl>r.RH)&&++c.back>=LINGER){iptal(i,'oyalandi');continue}
   if(done&&(c.side>0?cl>c.box.hi:cl<c.box.lo)){c.st='kazanim';c.g=i;c.tg=b[i][0];c.back=0;st='kazanim'}else if(i-c.g0>RUN/4)iptal(i,'kutu0');continue}
  if(st==='kazanim'){const out=c.side>0?l<c.stop:h>c.stop,hit=c.side>0?h>=c.tp:l<=c.tp;const a=c.side>0?(h-c.eg)/W:(c.eg-l)/W,rt=c.side>0?l<=c.eg+.03*W:h>=c.eg-.03*W;
   const E=(c.RH+c.RL)/2;if(c.rt==null&&!c.kac&&c.far>=.12&&rt){c.rt=i;c.trt=b[i][0]}else if(c.rt==null&&!c.kac&&i>c.g&&(c.side>0?h>=E:l<=E)){c.kac=1;c.ki=i;c.tk=b[i][0]}c.far=Math.max(c.far,a);c.eq=c.eq||a>=.5;
   const lost=done&&(c.side>0?cl<c.box.lo:cl>c.box.hi);
   c.back=lost?c.back+1:0;if(out||c.back>=3)iptal(i,out?'uc':'kutu');else if(hit){c.st='hedef';c.ti=i;c.te=b[i][0];st='range';c=null;r.i=i}else if(i-c.g>RUN/2){c.st='sure';c.ti=i;c.te=b[i][0];drop(i,'eskidi')}}}
 return{R,S,r,c,st}}
/* Range puanı, 0-100: kurala ne kadar uyduğu. Kazanma ihtimali değildir */
function puan(b,s,m,H,L){if(!(m-s>10))return null;const r={RH:H,RL:L,s},W=H-L,A=touches(b,r,s,m-1,1).length,B=touches(b,r,s,m-1,-1).length,g=goz(b,s,m,H,L),k=(v,a,z)=>Math.max(0,Math.min(1,(v-a)/(z-a)));let d=0;for(let j=s;j<m;j++)d=Math.max(d,Math.abs(b[j][4]-b[j][1])/W);
 const P=[['Kenar temasları',.6*k(Math.min(A,B),0,3)+.4*k(A+B,2,8),25],['EQ çalışması',k(g.eq,0,24),30],['İki kenar arasında gidip gelme',k(g.k,1,7),20],['Denge',1-k(g.kay,.02,.35),15],['Sıçramasız hareket',1-k(d,.25,.65),10]];
 return{t:Math.round(P.reduce((q,x)=>q+x[1]*x[2],0)),P:P.map(x=>[x[0],Math.round(100*x[1])])}}
if(typeof module!=='undefined')module.exports={puan,goz,kalite,engine,zone,touches,eqReact,openT};
