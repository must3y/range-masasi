// İlk 200 coinde yalnızca iyi range'leri seçer. Sayfa da aynı süzgeci kullanır.
const GENIS=75;
/* range içinde kenar dışında 4 ya da daha çok mum kapandıysa manipülasyon hakkı kullanılmış sayılır */
function kullanilmis(b,r){const W=r.RH-r.RL;let k=0;for(let j=r.s;j<b.length;j++)if(b[j][4]>r.RH+.08*W||b[j][4]<r.RL-.08*W)k++;return k>=4||!!r.swH||!!r.swL}
function iyiRange(E,b,tf,canli=true,esik=GENIS){if(!b||b.length<60)return null;const e=E.engine(b,canli,tf),n=b.length-1,p=b[n][4],c=e.c;let pu;
 if((e.st==='dev'&&c.out||e.st==='ic'||e.st==='kazanim')&&c.ok&&!c.kac){pu=E.puan(b,c.rs,c.i,c.RH,c.RL);return pu&&pu.t>=esik?{st:e.st,p:pu.t}:null}
 const r=e.r;/* manipülasyonunu yapmış range yeniden aday olmaz */if(e.st!=='range'||!r||kullanilmis(b,r)||p>r.RH||p<r.RL)return null;const T=d=>E.openT(b,E.touches(b,r,Math.max(r.s,(d>0?r.swH:r.swL)??0),n,d),n,d).length;if(Math.max(T(1),T(-1))<2)return null;pu=E.puan(b,r.s,b.length,r.RH,r.RL);return pu&&pu.t>=esik?{st:'range',p:pu.t}:null}
if(typeof module!=='undefined')module.exports={iyiRange,GENIS};
