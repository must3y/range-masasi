// Üst üste gelen yüksek hacim ölçümü, sayfadakiyle aynı
const HL=240,HQ=.98;
function hOlc(k,b,v24){const n=b.length-1;if(n<HL+6)return null;const q=i=>{let z=0,c=0;for(let j=Math.max(0,i-HL);j<i;j++){c++;if(b[j][5]<b[i][5])z++}return z/c},ms=36e5;let s=n;if(q(n)<HQ){s=n-1;while(s>=n-3&&q(s)<HQ)s--;if(s<n-3)return null}let a=s;while(a>HL-60&&a>1&&q(a-1)>=HQ)a--;const N=s-a+1;if(N<2)return null;const V=b.slice(Math.max(0,a-HL),a).map(x=>x[5]).sort((x,y)=>x-y),ort=V[V.length>>1]||1;let u=0,m=0;const o0=b[a][1];for(let i=a;i<=s;i++)u+=b[i][5];for(let i=a;i<=n;i++)m=Math.max(m,b[i][2]/o0-1,1-b[i][3]/o0);const d=b[n][4]/o0-1;return{k,n:N,sur:s>=n-1,t0:b[a][0],t1:b[s][0]+ms,kat:u/N/ort,d,yer:Math.abs(d)<.03&&m<.06,p:b[n][4],v24,b:b.slice(-84),a:b[a][0],s:b[s][0]}}
module.exports={hOlc};
