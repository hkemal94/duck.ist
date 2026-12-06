/*BANNER*/
/* Banner yapıcı: Görseller sekmesinde. Ürün fotoğrafı + yeşil panel + serif başlık + yıldızlar + sarı düğme, tuvalde çizilir.
   Kaynak: pano/banner.js; pano/gom.py panoya gömer. Fotoğraflar pano varlığı (sitedeki ürün fotoğrafları). */
const BP=[
 ['pixie_army','Canvie Pixie · Army','3298779630ec8588300f7d6ec8994b33',[.212,.372,.823,.84],'c'],
 ['pixie_rust','Canvie Pixie · Rust','c004f7862b1f30f8beefc189e85e5291',[.223,.378,.827,.831],'c'],
 ['pixie_sand','Canvie Pixie · Sand','80e5490c5fc1271b496a0167829911c3',[.212,.385,.8,.84],'c'],
 ['huge_shadow','Canvie Huge · Shadow','5102504bb8ebfbd19ae08e0ae1bcd96a',[.123,.142,.904,.868],'c'],
 ['huge_midnight','Canvie Huge · Midnight','7aa3be49acec27c7185374948886ba18',[.104,.138,.873,.868],'c'],
 ['huge_rust','Canvie Huge · Rust','077b9ac6f03591d9e5138a7defc72bf0',[.127,.132,.854,.868],'c'],
 ['huge_sand','Canvie Huge · Sand','15b13d3d36eb198b12f4ed8196102d36',[.123,.194,.885,.88],'c'],
 ['duckist_1','Canvie duck.ist','723711d49c25c9f93da77269be80996d',[.169,.151,.822,.868],'c'],
 ['free_yesil','Freebag · yeşil','1b66ff9af0ba6b0c3378e681c49d93fb',[.083,.532,.904,.76],'f'],
 ['free_kahve','Freebag · kahve','b042120067bbb799096cd4263e0a62e6',[.083,.52,.932,.757],'f'],
 ['free_lacivert','Freebag · lacivert','33b4034773ab00d371f744abe617af92',[.065,.502,.932,.732],'f'],
 ['shopper','Shopper Bag','2a7aa4f9cf6cae485c57cde2460a49ab',[.14,.02,.86,.86],'s']];
const BSUB={c:'Canvie çantalarda\n%18–27 indirim',f:'Freebag\nsu itici bel çantası',s:'Shopper Bag\ngünlük kanvas çanta'};
const BSL=['Bu yıl hediye\nkanvastan','Her pakette\nbir ördek','Şehrin\nyağmurunda,\nsenin omzunda','Ördek\nyağmurdan\nkorkmaz','İstanbul’u\nomzunda taşı','Küçük çanta,\nbüyük hediye','Bu Aralık\nördekli geçsin','Şehirli\nördekler için'];
const BF=[['d','Site · bilgisayar (2500×1000)',2500,1000],['m','Site · telefon (1080×1512)',1080,1512],['p','Instagram gönderi (1080×1350)',1080,1350],['s','Instagram hikâye (1080×1920)',1080,1920]];
const BM={p:'pixie_army',f:'d',h:'Aralık’ı\nyanına al',s:BSUB.c,c:'KEŞFET',y:'31 Aralık’a kadar'};
try{const o=JSON.parse(localStorage.getItem('duckist-banner')||'null');if(o)Object.assign(BM,o)}catch(e){}
const BIMG={};
const bImg=id=>BIMG[id]||(BIMG[id]=new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src='/_blob/'+id}));
const bFonts=()=>document.fonts?Promise.all(['400 100px Tinos','italic 400 100px Tinos','600 40px Poppins','400 40px Poppins'].map(f=>document.fonts.load(f).catch(()=>{}))):Promise.resolve();
const SPK=new Path2D('M50 4C53 38 62 47 96 50C62 53 53 62 50 96C47 62 38 53 4 50C38 47 47 38 50 4Z');
const STR=new Path2D('M50 6L62 40L97 39L68 60L80 94L51 72L20 93L33 59L4 38L39 40Z');
async function bmRender(cfg,cv){
 const P=BP.find(p=>p[0]===cfg.p)||BP[0],F=BF.find(f=>f[0]===cfg.f)||BF[0],W=F[2],H=F[3],yat=W/H>1.6;
 cv=cv||document.createElement('canvas');cv.width=W;cv.height=H;
 const [img]=await Promise.all([bImg(P[2]),bFonts()]);
 const x=cv.getContext('2d'),flt='filter' in x,G='sepia(.32) saturate(1.15) brightness(.86) contrast(1.06)';
 const iw=img.naturalWidth,ih=img.naturalHeight,b=P[3];
 x.fillStyle='#1d2a1f';x.fillRect(0,0,W,H);
 /* metin ölçüleri */
 const U=yat?H:W,tx=yat?.06*W:.089*W,tw=yat?.285*W:W-2*tx;
 const lines=(t,font,max)=>{x.font=font;const out=[];for(const para of String(t||'').split('\n')){let l='';for(const w of para.split(/\s+/).filter(Boolean)){const tt=l?l+' '+w:w;if(l&&x.measureText(tt).width>max){out.push(l);l=w}else l=tt}out.push(l)}return out.filter((l,i,a)=>l||a.length>1)};
 const hl=String(cfg.h||'').split('\n');let hs=(yat?.184*U:.13*U)*(hl.length>2?.82:1);
 const hw=s=>{x.font=`400 ${s}px Tinos, serif`;return Math.max(0,...hl.map(l=>x.measureText(l).width))};
 while(hs>12&&hw(hs)>tw)hs*=.95;
 const ss=yat?.062*U:.052*U,sl=cfg.s?lines(cfg.s,`italic 400 ${ss}px Tinos, serif`,tw):[];
 const cf=yat?.034*U:.032*U,ch=yat?.096*U:.088*U,cw=yat?.29*U:.26*U;
 const hH=hl.length*hs*.96,sH=sl.length?ss*.5+sl.length*ss*1.12:0,cH=(cfg.c||cfg.y)?ch+(yat?.056*U:.037*U):0,tH=hH+sH+cH;
 let ty,pTop=0,peak=.075*W;
 if(yat)ty=(H-tH)/2+.01*H;else{const pad=.075*W;const ph=Math.max(.32*H,tH+pad*1.9+peak);pTop=H-ph;ty=pTop+peak+pad*.85+(ph-peak-pad*1.85-tH)/2}
 /* fotoğraf bölgesi */
 const R=yat?{x:.44*W,y:0,w:.56*W,h:H}:{x:0,y:.02*H,w:W,h:pTop+peak*.5};
 const sw=(b[2]-b[0])*iw,sh=(b[3]-b[1])*ih,fill=yat?.8:.86;
 let s=Math.min(R.w*fill/sw,R.h*fill/sh);
 const dw=iw*s,dh=ih*s,cx=R.x+R.w*(yat?.5:.5),cy=R.y+R.h*(yat?.52:.54);
 const dx=cx-(b[0]+b[2])/2*iw*s,dy=cy-(b[1]+b[3])/2*ih*s;
 /* arka: bulanık fotoğraf */
 /* arka: fotoğrafın kenar şeritleri tuvale yayılır, bulanıklaştırılır */
 const ov=Math.min(dw,dh)*.2,ex=.03;
 if(flt)x.filter='blur('+Math.round(U*.05)+'px) '+G;
 x.drawImage(img,0,0,iw,ih*ex,-W*.1,-H*.1,W*1.2,dy+ov+H*.1);
 x.drawImage(img,0,ih*(1-ex),iw,ih*ex,-W*.1,dy+dh-ov,W*1.2,H*1.1-(dy+dh-ov));
 x.drawImage(img,0,0,iw*ex,ih,-W*.1,dy,dx+ov+W*.1,dh);
 x.drawImage(img,iw*(1-ex),0,iw*ex,ih,dx+dw-ov,dy,W*1.1-(dx+dw-ov),dh);
 x.filter='none';
 /* ön: kenarları eriyen fotoğraf */
 const o=document.createElement('canvas');o.width=W;o.height=H;const q=o.getContext('2d');
 if(flt)q.filter=G;q.drawImage(img,dx,dy,dw,dh);q.filter='none';
 q.globalCompositeOperation='destination-out';const fe=Math.min(dw,dh)*.16;
 const fade=(x0,y0,x1,y1,rx,ry,rw,rh)=>{const g=q.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,'rgba(0,0,0,1)');g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.fillRect(rx,ry,rw,rh)};
 fade(dx,0,dx+fe,0,dx,dy,fe,dh);fade(dx+dw,0,dx+dw-fe,0,dx+dw-fe,dy,fe,dh);fade(0,dy,0,dy+fe,dx,dy,dw,fe);fade(0,dy+dh,0,dy+dh-fe,dx,dy+dh-fe,dw,fe);
 x.drawImage(o,0,0);
 if(!flt){x.fillStyle='rgba(120,80,30,.14)';x.fillRect(0,0,W,H)}
 /* sıcak ışık, gölge */
 x.save();x.globalCompositeOperation='multiply';
 let g=x.createLinearGradient(W,0,W*.55,H*.9);g.addColorStop(0,'rgba(255,170,80,.30)');g.addColorStop(.5,'rgba(255,170,80,0)');x.fillStyle=g;x.fillRect(0,0,W,H);
 g=x.createRadialGradient(W*.6,H*.55,Math.min(W,H)*.3,W*.6,H*.55,Math.max(W,H)*.75);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(10,6,2,.55)');x.fillStyle=g;x.fillRect(0,0,W,H);x.restore();
 g=x.createLinearGradient(W,0,W*.6,H*.7);g.addColorStop(0,'rgba(255,190,110,.20)');g.addColorStop(1,'rgba(255,190,110,0)');x.fillStyle=g;x.fillRect(0,0,W,H);
 x.save();x.globalCompositeOperation='screen';
 for(const [fx,fy,fd,fo] of [[.06,.05,.07,.7],[.16,.16,.032,.8],[.82,.06,.085,.55],[.94,.22,.04,.8],[.72,.3,.024,.9],[.3,.08,.022,.9],[.95,.55,.055,.5],[.03,.4,.036,.6],[.55,.04,.028,.8]]){
  const px=R.x+fx*R.w,py=R.y+fy*R.h,r=fd*Math.min(R.w,R.h)/2;g=x.createRadialGradient(px,py,0,px,py,r);
  g.addColorStop(0,`rgba(255,214,140,${.95*fo})`);g.addColorStop(.45,`rgba(255,180,90,${.35*fo})`);g.addColorStop(1,'rgba(255,180,90,0)');x.fillStyle=g;x.fillRect(px-r,py-r,2*r,2*r)}
 x.restore();
 /* panel */
 x.beginPath();
 if(yat){const pw=.352*W,tip=.12*W;x.moveTo(0,0);x.lineTo(pw,0);x.lineTo(pw+tip,H/2);x.lineTo(pw,H);x.lineTo(0,H)}
 else{x.moveTo(0,pTop+peak);x.lineTo(W/2,pTop);x.lineTo(W,pTop+peak);x.lineTo(W,H);x.lineTo(0,H)}
 x.closePath();x.fillStyle='rgba(22,52,33,.92)';x.fill();
 /* yıldızlar */
 const st=(p,px,py,sz,lw,rot)=>{x.save();x.translate(px,py);x.scale(sz/100,sz/100);if(rot){x.translate(50,50);x.rotate(rot*Math.PI/180);x.translate(-50,-50)}x.lineWidth=lw;x.strokeStyle='#E9B949';x.lineJoin=x.lineCap='round';x.stroke(p);x.restore()};
 if(yat){const sy=Math.max(.015*H,ty-.11*H);st(SPK,.03*W,sy,.12*H,3.2);st(SPK,.072*W,Math.max(.01*H,sy-.03*H),.05*H,4);st(STR,.35*W,.2*H,.084*H,3.6,-12);st(STR,.33*W,.72*H,.09*H,3.4,14)}
 else{st(SPK,.074*W,ty-.11*W,.089*W,3.4);st(SPK,.154*W,ty-.13*W,.037*W,4.4);st(STR,.835*W,ty+.03*W,.07*W,3.8,-12);st(STR,.86*W,H-.095*W,.052*W,3.8,14)}
 /* metin */
 x.fillStyle='#F6EFE3';x.textBaseline='alphabetic';x.font=`400 ${hs}px Tinos, serif`;
 let yy=ty;for(const l of hl){yy+=hs*.96;x.fillText(l,tx,yy-hs*.2)}
 if(sl.length){yy+=ss*.5;x.font=`italic 400 ${ss}px Tinos, serif`;for(const l of sl){yy+=ss*1.12;x.fillText(l,tx,yy-ss*.25)}}
 if(cfg.c||cfg.y){yy+=yat?.056*U:.037*U;let cx2=tx;
  if(cfg.c){x.font=`600 ${cf}px Poppins, sans-serif`;if('letterSpacing' in x)x.letterSpacing=(cf*.04)+'px';const w2=Math.max(cw,x.measureText(cfg.c).width+cf*2.4);
   x.fillStyle='#F7AB25';x.beginPath();x.roundRect?x.roundRect(tx,yy,w2,ch,ch*.23):x.rect(tx,yy,w2,ch);x.fill();
   x.fillStyle='#2a1d05';x.textAlign='center';x.textBaseline='middle';x.fillText(cfg.c,tx+w2/2,yy+ch/2+cf*.04);x.textAlign='left';if('letterSpacing' in x)x.letterSpacing='0px';cx2=tx+w2+cf}
  if(cfg.y){x.font=`400 ${cf}px Poppins, sans-serif`;x.fillStyle='rgba(246,239,227,.85)';x.textBaseline='middle';x.fillText(cfg.y,cx2,yy+ch/2)}
  x.textBaseline='alphabetic'}
 return cv}
window.bmRender=bmRender;
let bmT=0;
function bmDraw(){cancelAnimationFrame(bmT);bmT=requestAnimationFrame(()=>{const c=document.getElementById('bmc');if(c)bmRender(BM,c).then(()=>{c.dataset.ok='1'}).catch(()=>{const e=document.getElementById('bmE');if(e)e.hidden=false})})}
function bmSec(){
 const o=(a,v)=>a.map(x=>`<option value="${x[0]}"${x[0]===v?' selected':''}>${esc(x[1])}</option>`).join('');
 return `<section class="card w3" id="bm"><h3>Banner yap</h3><p class="sub">Sloganı yaz, ürünü ve ölçüyü seç; görsel anında hazırlanır. “İndir”e bas, ikas’a ya da Instagram’a yükle. Yazdıkların bu cihazda hatırlanır.</p>
 <div class="bmg"><div class="bmf">
  <label>Ürün<select id="bmP">${o(BP.map(p=>[p[0],p[1]]),BM.p)}</select></label>
  <label>Ölçü<select id="bmF">${o(BF,BM.f)}</select></label>
  <label>Hazır slogan<select id="bmL"><option value="">Kendin yaz ya da seç</option>${BSL.map((t,i)=>`<option value="${i}"${t===BM.h?' selected':''}>${esc(t.replace('\n',' '))}</option>`).join('')}</select></label>
  <label><span>Başlık <span class="sub">· yeni satır için Enter</span></span><textarea id="bmH" rows="2">${esc(BM.h)}</textarea></label>
  <label>Alt yazı<textarea id="bmS" rows="2">${esc(BM.s)}</textarea></label>
  <div class="bm2"><label>Düğme<input id="bmC" value="${esc(BM.c)}"></label><label>Yanındaki yazı<input id="bmY" value="${esc(BM.y)}"></label></div>
  <div class="bt"><button type="button" id="bmD">İndir</button><button type="button" class="ghost" id="bmR">Baştan al</button></div>
  <p class="sub" id="bmE" hidden>Görsel çizilemedi; sayfayı yenile.</p>
 </div><div class="bmp"><canvas id="bmc" width="2500" height="1000" aria-label="Banner önizleme"></canvas></div></div></section>`}
function bmBind(){
 const R=document.getElementById('bm');if(!R)return;
 const keep=()=>{try{localStorage.setItem('duckist-banner',JSON.stringify(BM))}catch(e){}};
 const f=(id,k)=>{const e=document.getElementById(id);e.addEventListener('input',()=>{
  if(k==='p'){const a=BP.find(p=>p[0]===BM.p),b=BP.find(p=>p[0]===e.value);if(a&&b&&BM.s===BSUB[a[4]]){BM.s=BSUB[b[4]];document.getElementById('bmS').value=BM.s}}
  BM[k]=e.value;keep();bmDraw()})};
 document.getElementById('bmL').addEventListener('input',e=>{const t=BSL[+e.target.value];if(e.target.value===''||!t)return;BM.h=t;document.getElementById('bmH').value=t;keep();bmDraw()});
 document.getElementById('bmH').addEventListener('input',()=>{const l=document.getElementById('bmL');l.value=BSL.includes(BM.h)?String(BSL.indexOf(BM.h)):''});
 f('bmP','p');f('bmF','f');f('bmH','h');f('bmS','s');f('bmC','c');f('bmY','y');
 document.getElementById('bmR').addEventListener('click',()=>{Object.assign(BM,{h:'Aralık’ı\nyanına al',s:BSUB[(BP.find(p=>p[0]===BM.p)||BP[0])[4]],c:'KEŞFET',y:'31 Aralık’a kadar'});keep();render()});
 document.getElementById('bmD').addEventListener('click',async e=>{const b=e.currentTarget,c=document.getElementById('bmc');
  const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',.9));const fn=`duckist-banner-${BM.f}-${BM.p}.jpg`;
  if(dlx){try{await dlx.save({filename:fn,data:blob});b.textContent='İndirildi';setTimeout(()=>{if(b.isConnected)b.textContent='İndir'},2000);return}catch(_){}}
  const u=URL.createObjectURL(blob);const a=document.createElement('a');a.href=u;a.download=fn;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000)});
 bmDraw()}
/*BANNER-SON*/
