import re
v=open('v8.html').read();s=v[v.index("/*ENGINE*/"):v.rindex("}</script>")]
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('YOK',a[:90]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def cut(a,z,b):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+b+s[j:]
ek=open('ek.js').read()
R("zayif:'Deviasyon, likidite yok',dev:'Deviasyon'","zayif:'Karşıda likidite yok',dev:'Manipülasyon'")
R("ORD={dev:0,ic:.5,kazanim:1,kirmizi:2,range:3,zayif:4,yok:5}","ORD={kazanim:0,ic:.5,dev:1,range:2,zayif:3,kirmizi:4,yok:5}")
# uyarilar yalniz 15dk+
R("function change(k,o,a){","function change(k,o,a){if(a.tf<15)return;");R("kenarda deviasyon`","kenarda manipülasyon`")
R('<i class="dot ${x.st}"></i><span>${esc(x.t)}','<i class="dot ${x.st}"></i><span>${esc(x.t)}')
# grafik temasi
R("background:{color:K.bg},textColor:K.m,fontFamily:'Geist, system-ui, sans-serif'","background:{color:'rgba(0,0,0,0)'},textColor:K.m,fontFamily:'Figtree, system-ui, sans-serif'")
R("500 13px Geist","500 13px Figtree")
R("$('al').onclick=e=>{const b=e.target.closest('[data-c]');if(b)open(","$('al').onclick=e=>{const b=e.target.closest('[data-c]');if(b)go(")
# yalniz 15dk+ firsat sayilir
R("best=k=>per(k).sort(","best=k=>(l=>l.length?l:per(k))(per(k).filter(x=>x.tf>=15)).sort(")
R("all=()=>S.coins.flatMap(per)","all=()=>S.coins.flatMap(per).filter(x=>x.tf>=15)")
cut("function closed(){","const tms=","function closed(){return S.coins.flatMap(k=>TFS.filter(t=>t>=15).map(t=>S.A[t]?.[k])).filter(Boolean).flatMap(a=>a.e.S.filter(s=>s.ok&&s.g!=null&&(s.st==='hedef'||s.st==='iptal')).map(s=>({...s,k:a.k,tf:a.tf}))).sort((x,y)=>y.te-x.te)}\n")
# render
R("'dot '+(x&&x.st!=='zayif'?x.st:'yok')","'dot '+(x&&x.st!=='zayif'?x.st:'yok')+(x?.c?.side<0?' sh':'')")
R("if(!a)return;draw(a);","if(!a){puC(null);fir();if(view==='hs')hes();return}if(view==='gr')draw(a);")
R("S.coin+' '+TF[S.tf]+': '+","S.coin+' '+TFN[S.tf]+', '+")
cut(" const A=all();html('chips'","const need=",""" html('steps',adim(a));puC(a);fir();if(view==='hs')hes();
 html('list',S.coins.map(k=>[k,per(k).filter(x=>x.tf>=15).sort((x,y)=>rank(x)-rank(y))[0]]).filter(x=>x[1]).sort((x,y)=>rank(x[1])-rank(y[1])||S.coins.indexOf(x[0])-S.coins.indexOf(y[0])).map(([k,x])=>{const l=lit(x),z=x.st==='kazanim';return`<button data-c="${esc(k)}" data-tf="${l||x.st==='range'?x.tf:''}" aria-pressed="${k===S.coin}"><i class="dot ${l||x.st==='range'?x.st:'yok'} ${x.c&&x.c.side<0?'sh':''}"></i><b>${esc(k)}</b><span class="${z?(x.c.side>0?'g':'r'):l?'':'m'}">${z?`${x.c.side>0?'Long':'Short'}, ${TF[x.tf]}`:l?`Bekliyor, ${TF[x.tf]}`:x.st==='range'?`Range, ${TF[x.tf]}`:'Boş'}</span></button>`}).join(''));
 if(html('team',TEAM.map((t,i)=>`<div class="ki ${sus.has(i)?'sus':''}" id="t${i}"><button class="sk" data-s="${i}" aria-label="${t[0]} sesi ${sus.has(i)?'kapalı':'açık'}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z"/>${sus.has(i)?'<path d="M16 9.500l5 5M21 9.500l-5 5"/>':'<path d="M15.500 9a4 4 0 010 6M18 6.500a8 8 0 010 11"/>'}</svg>${sus.has(i)?'Sessiz':'Sesli'}</button><button class="yz" data-i="${i}" title="${t[2]}" aria-label="${t[0]} konuşsun">${yuz(i)}</button><span class="ad"><b>${t[0]}</b><span>${t[1]}</span></span></div>`).join(''))&&who>=0)$('t'+who)?.classList.add('on')}
"""+ek)
R("[['Tepe, RH',px(a.H)],['Orta, EQ',px((a.H+a.L)/2)],['Dip, RL',px(a.L)],['Genişlik',P((a.H-a.L)/a.L)],","(a.c&&lit(a)?(p=>[['Giriş',px(p.en)],['Stop',px(p.sl)],['Hedef',px(p.tp)],['RR',f(p.rr,1)]])(plan(a)).map(x=>[...x,1]):[]).concat([['Range high',px(a.H)],['EQ',px((a.H+a.L)/2)],['Range low',px(a.L)],['Genişlik',P((a.H-a.L)/a.L)],")
R("a.TL.length>1?'Aşağıda':'Yok']].map((x,i)=>`<div><span class=\"m\">${x[0]}</span><b>${x[1]}</b>${i===0||i===2?`<span class=\"m\">${tms(a,i?-1:1)}</span>`:i===1?`<span class=\"m\">${a.eq?'Çalışıyor, ':''}${a.eqn} tepki</span>`:''}</div>`)","a.TL.length>1?'Aşağıda':'Yok']]).map(x=>`<div><span class=\"m\">${x[0]}</span><b>${x[1]}</b>${x[0]==='Range high'||x[0]==='Range low'?`<span class=\"m\">${tms(a,x[0]==='Range low'?-1:1)}</span>`:x[0]==='EQ'?`<span class=\"m\">${a.eq?'Çalışıyor, ':''}${a.eqn} tepki</span>`:''}</div>`)")
R("$('list').onclick=e=>{const b=e.target.closest('[data-c]');if(b)open(","$('list').onclick=e=>{const b=e.target.closest('[data-c]');if(b)go(")
R("for(const t of[15,5,60,240,1440])","for(const t of[60,15,240,1440,5])");R("timer()}catch(e){if(inClaude)","hesapYerel();timer()}catch(e){if(inClaude)")
R("let tk=0;function tickf(){tk++;","let tk=0;function tickf(){tk++;if(tk%120===0)hesapAl();")
R("rf[tf]=false;render()}","rf[tf]=false;if(tf>=15)hesapYerel();render()}")
R("Canlı veriyi Toplantı sekmesine yapıştır.","Canlı veriyi Toplantı sekmesine yapıştır.")
# baglanti: hata sonsuza dek "taraniyor" kalmasin, buluttaki mumlar yedek olsun, arka plandaki sekme yavaslamasin
R("let api=0,gate=Promise.resolve();","let api=0,slot=0;")
R("function get(p){const g=gate;gate=g.then(()=>zz(62));return g.then(async()=>{","function get(p){const nw=Date.now();slot=Math.max(nw,slot+62);return zz(slot-nw).then(async()=>{")
R("async function boot(){mk();try{if(inClaude)throw 0;$('live').textContent='OKX’e bağlanıyor';","""const MURL='https://raw.githubusercontent.com/must3y/range-masasi/veri/mum.json';
async function yedek(){if(inClaude||S.mode)return;try{const r=await fetch(MURL+'?t='+Math.floor(Date.now()/3e5));if(!r.ok)throw 0;const m=await r.json();if(S.mode)return;S.mode='bulut';S.t=S.yt=m.t;S.coins=MAJ.filter(k=>m.B[30]?.[k]);for(const t in m.B){S.B[t]=m.B[t];S.coins.forEach(k=>{try{if(S.B[t][k])calc(k,+t)}catch(e){}})}render();yaz()}catch(e){}}
const yaz=()=>{if(S.mode==='bulut')$('live').textContent=S.err?`OKX’e ulaşılamıyor, ${tm(S.yt)} verisi`:`Hazır tarama, ${tm(S.yt,{hour:'2-digit',minute:'2-digit'})}`};
async function boot(){mk();if(!inClaude){await Promise.race([yedek(),zz(5000)]);hAl()}for(;;){try{await tara();S.err=false;return}catch(e){if(inClaude){await snap();return}S.err=true;await yedek();if(S.mode!=='bulut')$('live').textContent='OKX’e ulaşılamıyor';render()}await zz(2e4)}}
async function tara(){if(inClaude)throw 0;if(!S.mode)$('live').textContent='OKX’e bağlanıyor';""")
R("hesapYerel();timer()}catch(e){if(inClaude){await snap()}else $('live').textContent='OKX verisine ulaşılamadı. İnternetini kontrol edip sayfayı yenile.'}}","hesapYerel();timer()}")
R("S.t=Date.now();$('live').textContent=`Taranıyor, ${n}/","S.t=Date.now();S.n=n;$('live').textContent=`Taranıyor, ${n}/")
R("S.t=s.t;for(const t of TFS)","S.t=s.t;if(s.H){HS=s.H;hsrc='bulut'}for(const t of TFS)")
R("`Örnek veri: Binance spot, ${tm(s.t)}. Canlı veriyi Toplantı sekmesine yapıştır.`","`OKX, ${tm(s.t)} verisi. Canlısı sitede`")
R("$('paste').hidden=false","0")
R("const open=(k,tf)=>{S.coin=k;if(tf)setTf(tf);","const open=(k,tf)=>{S.coin=k;if(tf)setTf(tf);yer();")
# sinir cizgisi ve temiz range
R("function change(k,o,a){if(a.tf<15)return;","function change(k,o,a){if(a.tf<15||a.c&&!a.c.tz)return;")
R("const w=(a.H-a.L)/2;L.push([a.H+w,'Sınır',K.l,3],[a.L-w,'Sınır',K.l,3])}","const w=(a.H-a.L)/2,d=a.st==='dev'||a.st==='ic'?a.c.side:0;LIM=d?(d>0?a.L-w:a.H+w):null;if(a.st!=='kazanim'){if(d<=0)L.push([a.H+w,'Manipülasyon sınırı',K.dn,2]);if(d>=0)L.push([a.L-w,'Manipülasyon sınırı',K.dn,2])}}else LIM=null;")
R("let BX=null,","let LIM=null,BX=null,")
R("cs=ch.addCandlestickSeries();","cs=ch.addCandlestickSeries({autoscaleInfoProvider:o=>{const x=o();if(x&&x.priceRange&&LIM!=null){x.priceRange.minValue=Math.min(x.priceRange.minValue,LIM);x.priceRange.maxValue=Math.max(x.priceRange.maxValue,LIM)}return x}});")
R("['Genişlik',P((a.H-a.L)/a.L)],","['Genişlik',P((a.H-a.L)/a.L)],")
R("join(k,tf,await cd(k,tf,300));const x=await cd(k,tf,300,S.B[tf][k][0][0]);if(x.length)join(k,tf,x);calc(k,tf)","const e=S.B[tf]?.[k],ek=e?.length>=400?Math.ceil((Date.now()-e.at(-1)[0])/(tf*6e4))+2:999;if(ek<300)join(k,tf,await cd(k,tf,ek));else{join(k,tf,await cd(k,tf,300));const x=await cd(k,tf,300,S.B[tf][k][0][0]);if(x.length)join(k,tf,x)}calc(k,tf)")
R("$('live').textContent=`Taranıyor, ${n}/${S.coins.length*TFS.length}`;","$('live').textContent=S.yt?'Canlı, son mumlar ekleniyor':`Taranıyor, ${n}/${S.coins.length*TFS.length}`;")
R("&&!c.ok)st='zayif';","&&!c.ok)st='zayif';if(st==='dev'&&!c.out)st='range';")
R("return (S.A[tf]||(S.A[tf]={}))[k]={k,tf,","const cs=c&&st!=='range'?c.rs:r?.s,cm=c&&st!=='range'?c.i:b.length,cH=c&&st!=='range'?c.RH:r?.RH,cL=c&&st!=='range'?c.RL:r?.RL,pu=cs!=null?puan(b,cs,cm,cH,cL):null;return (S.A[tf]||(S.A[tf]={}))[k]={pu,k,tf,")
R("...(a.c?.box&&lit(a)?","...(a.pu?{range_puani_yuzde:a.pu.t}:{}),...(a.c?.box&&lit(a)?")

s=s.replace("Notification('Range masası'","Notification('Range Table'")
R("rank=x=>ORD[x.st]*10","rank=x=>ORD[x.st]*10+(lit(x)&&!x.c.tz?25:0)")
R("const l=lit(x),z=x.st==='kazanim'","const l=lit(x)&&x.c.tz,z=l&&x.st==='kazanim'")
R("by=s=>all().filter(a=>a.st===s)","by=s=>all().filter(a=>a.st===s&&(!lit(a)||a.c.tz))")
R("s.ok&&s.g!=null&&(s.st==='hedef'","s.ok&&s.tz&&s.g!=null&&(s.st==='hedef'")
R("new ResizeObserver(place).observe($('chart'))}","new ResizeObserver(place).observe($('chart'));ch.timeScale().subscribeSizeChange(place)}")
R("function sync(){","function sync(){if(ch)place();")
# ekip
cut("const TEAM=","const per=","""const TEAM=[['Ada','Ekip lideri','Toplantıyı yönetir, sanal hesabı ve kararı özetler.','rounded',1,'Sulafat','sıcak, kendinden emin ve profesyonel bir kadın yönetici'],['Deniz','Range uzmanı','Range tepesini, dibini, temasları ve alınmamış likiditeyi belirler.','airy',1.06,'Charon','sakin ve net konuşan bir erkek analist'],['Mert','Manipülasyon ve demand','Kenar dışına sarkmayı, demand kazanımını ve re-testi izler.','buttery',1.1,'Puck','canlı ama ölçülü konuşan genç bir erkek analist'],['Selin','Risk','Hedef, stop ve RR hesaplar, kötü kurulumu reddeder.','glassy',.95,'Kore','kararlı ve ciddi bir kadın risk yöneticisi'],['Kerem','Denetçi','Sonuçları ölçer, ekibin iddialarına itiraz eder.','buttery',.9,'Algieba','olgun, tok sesli ve ağırbaşlı bir erkek denetçi']];
""")
R("Çizdiğin ${d.y}","Çizdiğiniz ${d.y}");R("Yeşile körü körüne güvenmeyin.","Yeşil ışık tek başına yeterli değil.")
R("'Ekranda sonuçlanan kazanım yok. Uzun testte demandı tamamlananların yaklaşık %35-40’ı hedefe varmıştı.'","'Ekranda sonuçlanan kazanım yok. Geçmiş testte bu kural beş yılın dördünü hafif artıda, birini yüzde 17 ekside kapattı; kazandırdığı kanıtlanmadı.'")
cut("uzun_test:'","'})","uzun_test:'Aynı sanal hesap geçmiş veride, 10 coin, komisyon dahil, her yıl 10.000 ile başladı: bütün dakikalıklar 2025 sonu 8.397, 2026 sonu 6.142. 15dk 8.616 ve 5.648. 30dk 8.923 ve 8.536. 1sa 10.509 ve 10.425, tek artıda kalan ama şans payı içinde. 4sa 8.780 ve 9.240. Yani kural henüz kazandırdığını kanıtlamadı.'")if False else None
i=s.index("uzun_test:'")+11;j=s.index("'",i);s=s[:i]+"Her yıl 10.000 ile başlayan geçmiş test, komisyon dahil, yıl sonu 2022-2026: 10.463, 10.302, 10.158, 8.263, 10.519. Kârda biten işlem oranı yüzde 26-38. En büyük düşüş yüzde 25. Şans payı içinde, kanıt değil."+s[j:]
R("karne:(C=>","sanal_hesap:hozet(),ekrandaki_gecmis:(C=>")
R("'Selam! Buradayım, seni dinliyorum.'","'Hoş geldiniz efendim, sizi dinliyoruz.'")
R("'Yapay zekâ bağlı olmadığı için bunu anlayamıyorum, şu an yalnızca hazır cevaplarım var. Alttaki “Yapay zekâyı bağla” düğmesiyle ücretsiz bağlarsan normal sohbet ederiz.'","'Yapay zekâ bağlı olmadığı için buna cevap veremiyorum efendim. Aşağıdaki “Yapay zekâyı bağla” düğmesiyle bağlayabilirsiniz.'")
R("Masanın sahibiyle sesli toplantıdasın.","Masanın sahibi patronun; onunla sesli toplantıdasın.")
cut("Kurallar: Normal bir insan","\\nVERİ:","Hitap: Patronunla konuşuyorsun. Daima \"siz\" de, saygılı, sakin ve profesyonel ol; ara sıra \"efendim\" diyebilirsin ama her cümlede değil. \"Kanka\", \"abi\", \"sen\" ve laubali şakalar yasak. Deneyimli bir yatırımcı gibi düşün: o karar verir, sen bilgi verirsin; dalkavukluk yapma, kötü haberi açık söyle.\\nKurallar: Yalnızca onun SON sözüne cevap ver. Sormadığı şeyi anlatma, rapor okuma, kendini tanıtma. Selama kısa selamla karşılık ver. En fazla 2 kısa cümle; ayrıntı isterse 4. Sesli okunacak: doğal konuşma Türkçesi, düz metin, sembol ve liste yok. Yalnızca VERİ'deki sayıları kullan. Veri anlık değilse ve soru fiyatla ilgiliyse söyle. Kurulumun giriş, stop, hedef ve RR bilgisini verebilirsin ama gerçek para için al ya da sat deme, kaldıraç önerme, kâr vaat etme. Sanal hesabın ve testin zayıf sonucunu saklama.${many?` Birden çok kişi konuşuyor, öncekileri tekrar etme.`:''}")
R("many?`Ben ${TEAM[i][0]}. `:''","''")
R("kazanım|kazanıl|sark","kazan|demand|dimen|re-?test|sark")
R("/risk|stop|iptal|hedef|oran|ödül/.test(low)?3:","/bakiye|sanal|hesap|kasa|kâr|zarar/.test(low)?5:/risk|stop|iptal|hedef|oran|ödül/.test(low)?3:")
R("ids:all?","hs:topic===5,ids:all?");R("name:[topic>=0?topic:k?2:0]","name:[topic===5?0:topic>=0?topic:k?2:0]")
R("const kx=k;if(!k&&topic>=1&&topic<=3","const kx=k;if(topic===5)k=null;if(!k&&topic>=1&&topic<=3")
R("report(i,p0.k,false,p0.tf);const t=TEAM[i]","(p0.hs&&HS?`Sanal bakiye ${f(hoz1('r'),0)} USDT. ${HS.open.length} açık, ${HS.done.length} biten işlem var.`:report(i,p0.k,false,p0.tf));const t=TEAM[i]")
R("${TEAM[b.dataset.i][0]}, ${S.coin} için ne diyorsun?","${TEAM[b.dataset.i][0]}, ${S.coin} ${TFN[S.tf]} için ne diyorsun?")
R("Toplantı bitti.","Toplantı bitti.");R("tab('meetp');micOn()","tab('tp');micOn()")
# ses: once Gemini, olmazsa cihaz
cut("async function speak(text,i){","/* toplantı:","""let gsrc=[],gdur=0,gnot='',gctx=null,gab=null;const gstop=()=>{gab?.abort();gsrc.forEach(x=>{try{x.stop()}catch(e){}});gsrc=[]};
const uyan=()=>{if(inClaude)return;try{gctx=gctx||new(window.AudioContext||window.webkitAudioContext)();if(gctx.state==='suspended')gctx.resume()}catch(e){}};
/* Gemini sesi parça parça gelir, geldikçe çalınır */
async function gses(text,i){const t=TEAM[i];uyan();if(!gctx)throw 0;const id=M.id;gab=new AbortController();const ab=gab,tm0=setTimeout(()=>ab.abort(),25000);let at=0,artik=null,any=false,ilk=true,err=0;
 try{for(const m of['gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts']){const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:streamGenerateContent?alt=sse`,{method:'POST',signal:ab.signal,headers:{'Content-Type':'application/json','x-goog-api-key':gk},body:JSON.stringify({contents:[{role:'user',parts:[{text,speech_metadata:{style:t[6]+', İstanbul Türkçesiyle doğal konuşuyor'}}]}],generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{voice:t[5]}}}})});if(!r.ok){err=r.status;continue}
  const rd=r.body.getReader(),dc=new TextDecoder();let bf='';for(;;){const{done,value}=await rd.read();bf+=done?'\\n':dc.decode(value,{stream:true});let n;while((n=bf.indexOf('\\n'))>=0){const L=bf.slice(0,n).trim();bf=bf.slice(n+1);if(!L.startsWith('data:'))continue;let j;try{j=JSON.parse(L.slice(5))}catch(e){continue}
   for(const p of j.candidates?.[0]?.content?.parts||[]){const d=(p.inlineData||p.inline_data)?.data;if(!d)continue;if(id!==M.id||!voiceOn){ab.abort();return true}let u=Uint8Array.from(atob(d),c=>c.charCodeAt(0));if(ilk){ilk=false;if(u[0]===82&&u[1]===73&&u[2]===70)u=u.slice(44)}if(artik){const z=new Uint8Array(u.length+1);z[0]=artik[0];z.set(u,1);u=z;artik=null}if(u.length%2){artik=u.slice(-1);u=u.slice(0,-1)}if(!u.length)continue;
    const q=new Int16Array(u.buffer.slice(u.byteOffset,u.byteOffset+u.length)),b=gctx.createBuffer(1,q.length,24000),c=b.getChannelData(0);for(let k=0;k<q.length;k++)c[k]=q[k]/32768;const o=gctx.createBufferSource();o.buffer=b;o.connect(gctx.destination);at=Math.max(at,gctx.currentTime+.06);o.start(at);at+=b.duration;gsrc.push(o);any=true}}if(done)break}if(any)break}}
 catch(e){if(!any){if(id!==M.id)return true;throw{status:err}}}finally{clearTimeout(tm0)}
 if(!any)throw{status:err};while(id===M.id&&voiceOn&&gctx.currentTime<at+.05)await zz(80);gsrc=[];return true}
async function speak(text,i){const t=TEAM[i]||TEAM[0];if(tts){try{await tts.speak(text.slice(0,1900),{voice:t[3],rate:t[4]});return true}catch(e){return false}}
 if(gk&&!inClaude&&i>=0&&Date.now()>gdur){try{return await gses(text,i)}catch(e){gdur=Date.now()+(e?.status===429?6e5:e?.status?18e5:6e4);gnot=e?.status===429?'Doğal sesin ücretsiz sınırı doldu, şimdilik cihazın sesi okuyor.':'Doğal ses şu an alınamadı, cihazın sesi okuyor.'}}
 if(!syn)return false;return new Promise(r=>{const V=syn.getVoices().filter(v=>v.lang.toLowerCase().startsWith('tr')).sort((a,b)=>good(b)-good(a)),top=V.filter(v=>good(v)===good(V[0])),u=new SpeechSynthesisUtterance(text);u.lang='tr-TR';if(top.length)u.voice=top[Math.max(0,i)%top.length];u.rate=1;u.pitch=1;const g=setTimeout(()=>{syn.cancel();r(false)},4000+text.length*160);u.onend=()=>{clearTimeout(g);r(true)};u.onerror=()=>{clearTimeout(g);r(false)};syn.speak(u);window._u=u})}
""")
R("syn?.cancel();mark(-1)}","syn?.cancel();gstop();mark(-1)}");R("syn?.cancel()}};","syn?.cancel();gstop()}};")
R("if(p==='dinle')say2(x||'Seni dinliyoruz.',true)","if(p==='dinle')say2(x||(gnot?gnot+' ':'')+'Sizi dinliyoruz.',true),gnot=''")
R("'Başka sorun varsa yaz ya da toplantıyı başlat.'","(gnot||'Yazarak devam edebilir ya da toplantıyı başlatabilirsin.')")
R("async function ask(q,to){q=q.trim();","async function ask(q,to){uyan();q=q.trim();");R("$('meet').onclick=()=>{","$('meet').onclick=()=>{uyan();")
# sekmeler
cut("function tab(t){document","$('snd').onclick","tab('fr');\n")if False else None
i=s.rindex("function tab(t){document.querySelector('main')");j=s.index("$('snd').onclick",i);s=s[:i]+"tab('fr');\n"+s[j:]
R("boot().then(sync,sync)","window.__h=()=>HS;window.__tab=tab;hesapAl();boot().then(sync,sync)")
R("$('copy').hidden=false;","")
R("await gem('Yalnızca tamam yaz.',{});say2('Yapay zekâ bağlandı. Artık serbestçe konuşabilirsin.')","await gem('Yalnızca tamam yaz.',{});gdur=0;say2('Yapay zekâ bağlandı. Doğal sesler de bu anahtarla çalışır.')")
s=s.replace('deviasyon','manipülasyon').replace('Deviasyon','Manipülasyon').replace('mum kapanınca yeşil yanar.','mum kapanınca Range sekmesine düşer.').replace('manipülasyon (turuncu)','manipülasyon')
R("hesapAl();boot()","if(YB.coin&&MAJ.includes(YB.coin))S.coin=YB.coin;if(TFS.includes(YB.tf))setTf(YB.tf);if(VG().some(x=>x[0]===YB.view)&&YB.view!=='fr')tab(YB.view);yeniMi();hesapAl();boot()")
R(":a.st==='kazanim'?`${a.c.side>0?'Demand kazanıldı':'Demand kaybedildi'}, ${a.c.rt",":a.st==='kazanim'&&a.c.kac?`${a.c.side>0?'Demand kazanıldı':'Demand kaybedildi'} ama fiyat re-test vermeden EQ’ya gitti. Kurala göre bu range’de işlem yok, yalnızca izlemek için duruyor.`:a.st==='kazanim'?`${a.c.side>0?'Demand kazanıldı':'Demand kaybedildi'}, ${a.c.rt")
R("a.st==='kazanim'?`${k} ${kenar(a.c)} kenardaki","a.st==='kazanim'&&a.c.kac?`${k} demand tamamlandı ama re-test vermeden EQ’ya gitti, işlem iptal.`:a.st==='kazanim'?`${k} ${kenar(a.c)} kenardaki")
R("if(a.st==='kazanim')L.push([a.c.tp","if(a.st==='kazanim'&&!a.c.kac)L.push([a.c.tp")
R("(a.c&&lit(a)?(p=>","(a.c&&lit(a)&&!a.c.kac?(p=>")
R("S.coins=t.filter(x=>ok.has(x.instId))","OKL=ok;S.coins=t.filter(x=>ok.has(x.instId))")
R("hesapYerel();timer()}","hesapYerel();timer();hAl();setInterval(hAl,3e5)}")
R("data-tf=\"${x.tf}\"><i class=\"dot ${x.st}\"></i><span>${esc(x.t)}","data-tf=\"${x.tf}\"${x.h?' data-h=\"1\"':''}><i class=\"dot ${x.st}\"></i><span>${esc(x.t)}")
R("$('al').onclick=e=>{const b=e.target.closest('[data-c]');if(b)go(","$('al').onclick=e=>{const b=e.target.closest('[data-c]');if(b&&b.dataset.h)return hDet(b.dataset.c);if(b)go(")
R("sanal_hesap:hozet(),","sanal_hesap:hozet(),hacim_girisi:Object.values(HV).filter(o=>o.n>=3).sort((a,b)=>b.n-a.n).slice(0,8).map(o=>({c:o.k,ust_uste_saat:o.n,normalin_kati:+o.kat.toFixed(1),fiyat_degisimi_yuzde:+(o.d*100).toFixed(1),suruyor:o.sur})),hacim_testi:'3 saat üst üste yüksek hacimden sonra 24 saatte +%10 görme ihtimali %30, -%10 görme %22, rastgele anda %10 ve %7. Büyük hareketi haber verir, yönü vermez.',")
# sesler: herkesin sesi sabit, motor kendiliginden degismez
i=s.index("async function gses(text,i){");s=s[:i]+"""/* herkesin sesi sabittir: tür (doğal ya da cihaz) kendiliğinden değişmez, cihaz sesi kişi başına bir kez seçilip saklanır */
let sus=new Set(),skip={},smd='';try{sus=new Set(JSON.parse(localStorage.getItem('range-masasi-sus'))||[]);skip=JSON.parse(localStorage.getItem('range-masasi-sesler'))||{};smd=localStorage.getItem('range-masasi-ses-turu')||''}catch(e){}
let duz=.7,gkn=null;try{const v=+localStorage.getItem('range-masasi-duzey');if(v>=.05&&v<=1)duz=v}catch(e){}$('sv').value=Math.round(duz*100);const kis=()=>{if(!gkn){gkn=gctx.createGain();gkn.connect(gctx.destination)}gkn.gain.value=duz*duz;return gkn};$('sv').oninput=()=>{duz=+$('sv').value/100;if(gkn)gkn.gain.value=duz*duz;yaz2('range-masasi-duzey',duz)};
const yaz2=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}},dogal=()=>gk&&!inClaude&&smd!=='cihaz',KAD=[0,3],PIT=[1.05,1,1.18,.92,.82];
function vkUI(){$('vk').hidden=inClaude||!gk;$('svl').hidden=inClaude;$('vk').textContent='Ses türü: '+(dogal()?'doğal':'cihaz')}
const sesler=()=>new Promise(r=>{const al=()=>syn.getVoices().filter(v=>v.lang.toLowerCase().startsWith('tr'));let n=0;const b=()=>{const v=al();v.length||n++>15?r(v):setTimeout(b,100)};b()});
async function cihaz(text,i){if(!syn)return false;const V=(await sesler()).sort((a,b)=>good(b)-good(a)||a.name.localeCompare(b.name));let v=V.find(v=>v.voiceURI===skip[i]);if(!v&&V.length&&i>=0){const kd=V.filter(v=>/emel|filiz|yelda|female|kad[ıi]n/i.test(v.name)),er=V.filter(v=>/ahmet|tolga|cem|\\bmale|erkek/i.test(v.name)),L=(KAD.includes(i)?kd:er);v=L.length?L[KAD.includes(i)?KAD.indexOf(i)%L.length:[1,2,4].indexOf(i)%L.length]:V[0];skip[i]=v.voiceURI;yaz2('range-masasi-sesler',JSON.stringify(skip))}
 return new Promise(r=>{const u=new SpeechSynthesisUtterance(text);u.lang='tr-TR';if(v||V[0])u.voice=v||V[0];u.rate=1;u.pitch=PIT[i]??1;u.volume=duz;const g=setTimeout(()=>{syn.cancel();r(false)},4000+text.length*160);u.onend=()=>{clearTimeout(g);r(true)};u.onerror=()=>{clearTimeout(g);r(false)};syn.speak(u);window._u=u})}
"""+s[i:]
R("for(const m of['gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts']){","for(const m of['gemini-3.8-flash-tts']){")
R("speech_metadata:{style:t[6]+', İstanbul Türkçesiyle doğal konuşuyor'}","speech_metadata:{style:'Sakin, net ve profesyonel; İstanbul Türkçesi. Ses tonu ve hız her cümlede aynı.'}")
R("o.connect(gctx.destination)","o.connect(kis())")
i=s.index(" if(gk&&!inClaude&&i>=0&&Date.now()>gdur){");j=s.index("\n/* toplantı:",i)
s=s[:i]+""" if(i>=0&&dogal()){if(Date.now()>gdur)for(let k=0;k<2;k++){try{return await gses(text,i)}catch(e){if(e?.status===429||k){gdur=Date.now()+(e?.status===429?6e5:6e4);gnot=e?.status===429?'Doğal sesin ücretsiz sınırı doldu, 10 dakika yazıyla cevap veriyorum. İstersen ses türünü “cihaz” yap.':'Doğal ses şu an alınamadı, bu cevabı yazıyla verdim.'}}}else gnot='Doğal ses molada, yazıyla cevap veriyorum. İstersen ses türünü “cihaz” yap.';return true}
 return cihaz(text,i)}"""+s[j:]
R("if(voiceOn){phase('konus'","if(voiceOn&&!sus.has(i)){phase('konus'")
R("$('vo').onclick=","$('vk').onclick=()=>{smd=dogal()?'cihaz':'dogal';yaz2('range-masasi-ses-turu',smd);gdur=0;gstop();syn?.cancel();vkUI()};$('vo').onclick=")
R("function aiUI(){","function aiUI(){setTimeout(vkUI);")
i=s.index("$('team').onclick=e=>{");s=s[:i]+"$('team').addEventListener('click',e=>{const b=e.target.closest('[data-s]');if(!b)return;const i=+b.dataset.s;sus.has(i)?sus.delete(i):sus.add(i);yaz2('range-masasi-sus',JSON.stringify([...sus]));if(who===i&&sus.has(i)){try{tts?.stop()}catch(x){}syn?.cancel();gstop()}render()});"+s[i:]
R("(a.st==='kazanim'&&a.c.rt!=null?'Re-test geldi':LBL[a.st])","(a.st==='kazanim'&&a.c.kac?'İptal, re-testsiz EQ':a.st==='kazanim'&&a.c.rt!=null?'Re-test geldi':LBL[a.st])")
R("rank=x=>ORD[x.st]*10","rank=x=>ORD[x.st]*10+(x.c?.kac?25:0)")
R("const l=lit(x)&&x.c.tz,","const l=lit(x)&&x.c.tz&&!x.c.kac,")
R("by=s=>all().filter(a=>a.st===s&&(!lit(a)||a.c.tz))","by=s=>all().filter(a=>a.st===s&&(!lit(a)||a.c.tz&&!a.c.kac))")
e=open('engine18.js').read().split("if(typeof module")[0]+open('genis.js').read().split("if(typeof module")[0];h=open('hesap.js').read().split("if(typeof module")[0]
o=open('yeni.html').read()+"{\n"+s.replace("/*ENGINE*/",e+h)+"}</script></body></html>\n"

def O(a,b):
    global o
    assert o.count(a)==1,(o.count(a),a[:90]); o=o.replace(a,b)
O("{text,speech_metadata:{style:'Sakin, net ve profesyonel; İstanbul Türkçesi. Ses tonu ve hız her cümlede aynı.'}}","{text}")
O("generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{voice:t[5]}}}","generationConfig:{responseModalities:['AUDIO'],temperature:.2,seed:7,speechConfig:{voiceConfig:{voice:sesAdi(i)}}}")
O("$('vk').textContent='Ses türü: '+(dogal()?'doğal':'cihaz')","$('vk').textContent=ozB?'Sesler tanımlanıyor':'Ses türü: '+(!dogal()?'cihaz':smd==='hazir'||!ozel?'hazır':'tanımlı')")
O("smd=dogal()?'cihaz':'dogal';yaz2('range-masasi-ses-turu',smd);","smd=smd==='cihaz'?'dogal':smd==='hazir'||!ozel?'cihaz':'hazir';yaz2('range-masasi-ses-turu',smd);if(!M.on)kullan=ozel;")
O("$('mic').textContent={dinle:'Bitirdim',dusun:'Vazgeç',konus:'Sözünü kes',bos:'Konuş'}[p];","$('mic').textContent={dinle:'Bitirdim',yazi:'Vazgeç',dusun:'Vazgeç',konus:'Sözünü kes',bos:'Konuş'}[p];if(p==='yazi')say2('Sözünüz yazıya dökülüyor.');")
O("const say2=(t,on)=>{$('ph').textContent=t;$('ph').classList.toggle('on',!!on)};","const say2=(t,on)=>{$('ph').textContent=t;$('ph').classList.toggle('on',!!on);setTimeout(mbCiz)};")
O("const R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R||inClaude)return noMic();","if(kulVar()){if(rec){const r=rec;rec=null;r.onend=null;try{r.abort()}catch(e){}}return void kulAc()}const R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R||inClaude)return noMic();")
O("setTimeout(done,1500)","setTimeout(done,2500)")
O("$('mic').onclick=()=>{if(M.ph==='dinle')done();","$('mic').onclick=()=>{if(M.ph==='dinle'){if(kul&&!$('q').value.trim())kulBitir();else done()}")
O("function endMeet(){M.on=false;quiet();micOff();","function endMeet(){M.on=false;quiet();micOff();kulKapa();kullan=ozel;")
O("quiet();M.on=true;$('meet').textContent='Toplantıyı bitir';","quiet();kullan=ozel;M.on=true;$('meet').textContent='Toplantıyı bitir';")
O("return $('key').focus();gk=v;","return $('key').focus();if(v!==gk)sesUnut();gk=v;")
O("say2('Yapay zekâ bağlandı. Doğal sesler de bu anahtarla çalışır.')","say2('Yapay zekâ bağlandı. Ekibin sesleri tanımlanıyor.');sesKur()")
O("manipülasyonda dışarıda en az bir mum kapanışı olması kurulumu güçlendirir, EQ seviyesinin çalışması artı puandır.","manipülasyonda en az bir mum kenarın dışında kapanmalı, yalnız iğne sayılmaz, EQ seviyesi çalışmalıdır. range_puani_yuzde range'in kurala ne kadar uyduğudur, kazanma ihtimali değildir. Demand sonrası re-test gelmeden fiyat EQ'ya giderse işlem yoktur.")
O("Yalnızca onun SON sözüne cevap ver.","Yalnızca onun SON sözüne cevap ver. Söz sesten yazıya çevrildi; yanlış yazılmış bir terim ya da coin adı varsa bağlamdan doğrusunu anla, gerçekten anlaşılmıyorsa kısaca neyi sorduğunu sor.")
O("if(t==='tp')sky($('sky2'),170);","if(t==='tp'){sky($('sky2'),170);if(!M.on)sesKur()}")
O("}catch(e){if(e?.status===429||k){","}catch(e){if((e?.status===404||e?.status===400||e?.status===403)&&kullan&&smd!=='hazir'){sesUnut();continue}if(e?.status===429||k){")
o=o.replace('Bağlantı koptu, yeniden deneniyor','Yeniden bağlanıyor')

# seviye cizgileri range'in basladigi mumdan saga uzar
O("x.globalAlpha=1})}})}]}};","x.globalAlpha=1;const sg=x.canvas.width/h;for(const q of cizgi){const y=cs.priceToCoordinate(q.p);if(y===null)continue;const X=Math.max(0,(ts.timeToCoordinate(q.a)??0)-w/2);if(X>=sg)continue;x.strokeStyle=q.c;x.lineWidth=Math.max(1,Math.round(h*1.2));x.setLineDash({1:[2*h,3*h],2:[6*h,5*h],3:[8*h,5*h]}[q.s]||[]);x.beginPath();const yy=Math.round(y*v)+.5;x.moveTo(X*h,yy);x.lineTo(sg*h,yy);x.stroke()}x.setLineDash([])})}})}]}};")
O("cnt=0,boxes=[],","cnt=0,boxes=[],cizgi=[],")
O("const nk=S.coin+S.tf+JSON.stringify(L);","{const rb=T(a.r?.s??a.c?.rs??0),sb=a.c&&a.st==='kazanim'?T(a.c.i):rb;cizgi=L.map(x=>({p:x[0],c:x[2],s:x[3],a:x[1]==='Hedef'||x[1]==='İptal'?sb:rb}));req()}const nk=S.coin+S.tf+JSON.stringify(L);")
O("lineStyle:x[3],lineWidth:1,axisLabelVisible:true","lineStyle:x[3],lineWidth:1,lineVisible:false,axisLabelVisible:true")
o=o.replace('Dışarıda mum kapanışı var, daha sağlıklı.','Mum dışarıda kapandı, manipülasyon geçerli.').replace('Henüz dışarıda mum kapanışı yok, yalnızca iğne.','Mum henüz dışarıda kapanmadı, yalnız iğne sayılmaz.').replace('Long ve short fırsatları giriş','Long ve short kurulumları giriş')

# ust seritte BTC ve ETH: anlik fiyat, 03:00'ten (00:00 UTC) beri degisim; yalnizca canli veriyle
O("let sock,wait=1e3,","""const FY={};function fiyat(k,p,o){if((k==='BTC'||k==='ETH')&&p>0){FY[k]=[p,o>0?o:FY[k]?.[1]];fiyCiz()}}
function fiyCiz(){html('fiy',['BTC','ETH'].filter(k=>FY[k]).map(k=>{const[p,o]=FY[k],d=o?p/o-1:null;return`<span><b>${k}</b>${px(p)}${d===null?'':`<i class="${d<0?'r':'g'}">${d<0?'-':'+'}${P(Math.abs(d),2)}</i>`}</span>`}).join(''))}
let sock,wait=1e3,""")
O("OKL=ok;S.coins=t.filter(","OKL=ok;for(const x of t)if(ok.has(x.instId))fiyat(x.instId.split('-')[0],+x.last,+x.sodUtc0);S.coins=t.filter(")
O("if(!p)return;S.t=Date.now();","if(!p)return;S.t=Date.now();fiyat(k,p,+d.sodUtc0);")
O("render();$('live').textContent=`OKX, ${tm(s.t)} verisi. Canlısı sitede`","render();$('live').innerHTML=`<span style=\"color:var(--or)\">Eski veri, ${tm(s.t)}.</span> <a href=\"https://must3y.github.io/range-masasi/\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--liq)\">Canlı siteyi aç</a>`")

O("args:S.coins.map(k=>({channel","args:[...S.coins,...S.ek].map(k=>({channel")
O("await Promise.all(S.coins.map(async k=>{if(!S.B[tf]?.[k])return;","await Promise.all([...S.coins,...S.ek].map(async k=>{if(!S.B[tf]?.[k])return;")
O("hesapAdim(HS,S.B,t,engine)","hesapAdim(HS,Object.fromEntries(Object.entries(S.B).map(([q,z])=>[q,Object.fromEntries(S.coins.filter(k=>z[k]).map(k=>[k,z[k]]))])),t,engine)")
O("kurulumlar:all().filter(","kurulumlar:hep().filter(")
O("if(s.H){HS=s.H;hsrc='bulut'}for(const t of TFS)if(S.B[t])S.coins.forEach(k=>calc(k,t));","if(s.H){HS=s.H;hsrc='bulut'}for(const t of TFS)if(S.B[t])S.coins.forEach(k=>calc(k,t));if(s.R)gKur(s.R);")
O("const S={coin:'BTC',tf:30,coins:[],","const S={coin:'BTC',tf:30,coins:[],ek:[],")

i1=o.index("html('list',S.coins.map(k=>[k,per(k)");i2=o.index("}).join(''));",i1)+len("}).join(''));");o=o[:i1]+"lisCiz();"+o[i2:]

O("function get(p){const nw=Date.now();slot=Math.max(nw,slot+62);return zz(slot-nw)","let hslot=0;function get(p,hiz){const nw=Date.now();let bk;if(hiz){hslot=Math.max(nw,hslot+40);bk=hslot-nw;slot=Math.max(nw,slot)+62}else{slot=Math.max(nw,slot+62);bk=slot-nw}return zz(bk)")
O("const cd=(k,tf,n,after)=>get(`/api/v5/market/candles?instId=${k}-USDT-SWAP&bar=${BAR[tf]}&limit=${n}${after?'&after='+after:''}`)","const cd=(k,tf,n,after,hiz)=>get(`/api/v5/market/candles?instId=${k}-USDT-SWAP&bar=${BAR[tf]}&limit=${n}${after?'&after='+after:''}`,hiz)")
O("b.disabled=!x;","b.disabled=!x&&(S.mode!=='live'||gyuk[S.coin]===2);")
O("if(!a){puC(null);fir();","if(!a){if(view==='gr')bosGraf();puC(null);fir();")
O("if(view==='gr')draw(a);$('px')","$('gd').classList.remove('yuk');if(view==='gr')draw(a);$('px')")
O("if(b)open(S.coin,+b.dataset.v)};$('al')","if(b){open(S.coin,+b.dataset.v);ekYukle(S.coin)}};$('al')")
O("if(sig!==key){const fit=!key.startsWith(now);","if(sig!==key){const fit=!key.startsWith(now);if(fit)ch.applyOptions({watermark:{visible:true,text:S.coin+' '+TFN[S.tf],color:'#ffffff38',fontSize:innerWidth<620?18:26,horzAlign:'left',vertAlign:'top'}});")
o=o.replace('/*SURUM*/',__import__('json').dumps(__import__('json').load(open('surum.json')),ensure_ascii=False));open('index.html','w').write(o);print(len(o))
for w in['deviasyonda','meetp',"'krp'","'alp'","'chips'","'kt'"]:print(w,o.count(w))
