'use strict';
/* Vida, somun ve güneş camı çizimleri. Birimler milimetre; ölçüler katalogdan, başlık biçimi temsilî. */
const RENK={füme:'#4a4f52',kahve:'#7a4a24',kahverengi:'#7a4a24',yeşil:'#3f6b46',sarı:'#f3c81f','antifar sarı':'#f6d02f','açık sarı':'#f7e48b',turuncu:'#ee7d23',mor:'#7a4fa3','açık mor':'#c7b0de',pembe:'#e87aa5','açık pembe':'#f5c3d6',kırmızı:'#cf2e2e','ateş kırmızı':'#e0401c','açık kırmızı':'#ee9a95',mavi:'#2f6fc4','açık mavi':'#9fcbee','koyu mavi':'#1f3a73',gri:'#8d9599','açık füme':'#a9b0b3','açık yeşil':'#a9d6a4',bordo:'#6e1a2c',zümrüt:'#0e7c5b',altın:'#d6a62c',gümüş:'#bcc4c8','kiraz çiçeği':'#e9a0b6','cam göbeği':'#35b9c4'};
let CNO=0;
const sayi=v=>String(v).replace('.',',');
function metal(id,altin){const r=altin?['#fff0b8','#d8a633','#8d6516']:['#ffffff','#aab4b8','#5f6a6e'];return `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset=".08" stop-color="${r[0]}"/><stop offset=".5" stop-color="${r[1]}"/><stop offset="1" stop-color="${r[2]}"/></linearGradient>`}
function vidaParca(v,ad,id){
  const c=v[0]||1.4,b=v[1]||4,k=v[2]||c*1.6,kel=/kel/i.test(ad),tup=/tüp/i.test(ad),sivri=/burgu|kılavuz/i.test(ad),hk=kel?0:k*.42;
  let s='',y=k/2;
  const uc=sivri?`L${b-c*.7} ${y-c/2}L${b} ${y-c*.12}L${b} ${y+c*.12}L${b-c*.7} ${y+c/2}`:`L${b-.15} ${y-c/2}L${b} ${y-c/2+.15}L${b} ${y+c/2-.15}L${b-.15} ${y+c/2}`;
  s+=`<path d="M0 ${y-c/2}${uc}L0 ${y+c/2}z" fill="url(#${id})" stroke="#3b4549" stroke-width=".05"/>`;
  if(!tup)for(let x=.35;x<b-(sivri?c*.75:.2);x+=.3)s+=`<path d="M${x.toFixed(2)} ${y-c/2}l.16 ${c}" stroke="#3b4549" stroke-width=".06" opacity=".55"/>`;
  else s+=`<path d="M${b*.55} ${y-c/2}v${c}M${b*.55} ${y-c*.25}H${b}M${b*.55} ${y+c*.25}H${b}" stroke="#3b4549" stroke-width=".06" fill="none"/>`;
  if(!kel)s+=`<path d="M0 ${y-k/2}Q${-hk*1.25} ${y-k/2} ${-hk} ${y}Q${-hk*1.25} ${y+k/2} 0 ${y+k/2}z" fill="url(#${id})" stroke="#3b4549" stroke-width=".05"/>`;
  return {s,x0:-hk,en:b+hk,boy:k,c,b,k,hk,kel};
}
function basliktan(ad,k,cx,cy,id){
  let s=`<circle cx="${cx}" cy="${cy}" r="${k/2}" fill="url(#${id})" stroke="#3b4549" stroke-width=".05"/>`;
  const r=k*.36;
  if(/yıldız/i.test(ad))s+=`<path d="M${cx-r} ${cy}H${cx+r}M${cx} ${cy-r}V${cy+r}" stroke="#2b3437" stroke-width="${k*.13}" stroke-linecap="round"/>`;
  else if(/elmas/i.test(ad))s+=`<path d="M${cx-r} ${cy}L${cx} ${cy-r}L${cx+r} ${cy}L${cx} ${cy+r}z" fill="#2b3437" opacity=".75"/>`;
  else s+=`<path d="M${cx-k*.5} ${cy}H${cx+k*.5}" stroke="#2b3437" stroke-width="${k*.13}"/>`;
  return s;
}
/* kucuk resim */
function vidaResmi(u){
  const id='m'+CNO++,altin=/altın/i.test(u.a);
  if(u.n){return somunResmi(u,id,altin)}
  const p=vidaParca(u.v,u.a,id),W=11.5,H=9.2,ox=(W-p.en-p.k-.8)/2;
  return `<svg class="gor" viewBox="0 0 ${W} ${H}" role="img" aria-label="${u.a} çizimi"><defs>${metal(id,altin)}</defs>${basliktan(u.a,p.k,ox+p.k/2,H/2,id)}<g transform="translate(${ox+p.k+.8+p.hk} ${H/2-p.k/2})">${p.s}</g></svg>`;
}
function somunResmi(u,id,altin){
  const ic=u.n[0]||1.4,d=u.n[1]||2.3,g=u.g,pl=/plastik/i.test(u.a),W=5,H=4,cx=g==='Dübel'?1.2:2.5,cy=2;let s;
  const f=pl?'#dfe9ec':`url(#${id})`,st='stroke="#3b4549" stroke-width=".04"';
  if(/köşeli/i.test(u.a))s=`<path d="M${[0,1,2,3,4,5].map(i=>{const a=i*Math.PI/3+.52;return (cx+d/2*Math.cos(a)).toFixed(3)+' '+(cy+d/2*Math.sin(a)).toFixed(3)}).join('L')}z" fill="${f}" ${st}/>`;
  else if(/yıldız/i.test(u.a))s=`<path d="M${Array.from({length:60},(_,i)=>{const a=i*Math.PI/30,r=d/2*(.93+.07*Math.cos(6*a));return (cx+r*Math.cos(a)).toFixed(3)+' '+(cy+r*Math.sin(a)).toFixed(3)}).join('L')}z" fill="${f}" ${st}/>`;
  else s=`<circle cx="${cx}" cy="${cy}" r="${d/2}" fill="${f}" ${st}/>`;
  s+=/şapka/i.test(u.a)?`<circle cx="${cx}" cy="${cy}" r="${d*.33}" fill="#fff" opacity=".35"/>`:`<circle cx="${cx}" cy="${cy}" r="${ic/2}" fill="#fff" ${st}/>`;
  if(g==='Dübel'){const L=/kısa/i.test(u.a)?1.2:2;s+=`<rect x="2.4" y="${cy-d/2}" width="${L}" height="${d}" rx=".08" fill="#dfe9ec" ${st}/><path d="M2.4 ${cy-ic/2}h${L}M2.4 ${cy+ic/2}h${L}" stroke="#3b4549" stroke-width=".03" stroke-dasharray=".12 .08"/>`}
  return `<svg class="gor" viewBox="0 0 ${W} ${H}" role="img" aria-label="${u.a} çizimi"><defs>${metal(id,altin)}</defs>${s}</svg>`;
}
/* olculu buyuk cizim; renk: cizgi rengi */
function vidaOlculu(u,renk){
  const id='m'+CNO++,p=vidaParca(u.v,u.a,id),W=12.6,H=5.4,ust=1.35,ox=.55+p.k+.9+p.hk+Math.max(0,(W-2.9-p.k-p.en)/2-.5),t=(x,y,m)=>`<text x="${x}" y="${y}" font-size=".56" font-weight="600" text-anchor="middle" fill="${renk}" font-family="Barlow,sans-serif">${m}</text>`,c=d=>`<path d="${d}" stroke="${renk}" stroke-width=".045" fill="none"/>`;
  const bx=ox-p.hk-.9-p.k/2,cy=ust+1.25,top=cy-p.k/2;
  return `<svg viewBox="0 0 ${W} ${H-.5}" role="img" aria-label="${u.a}"><defs>${metal(id,/altın/i.test(u.a))}</defs>${basliktan(u.a,p.k,bx,cy,id)}<g transform="translate(${ox} ${top})">${p.s}</g>`
  +c(`M${ox} ${cy+1.5}H${ox+p.b}M${ox} ${cy+1.3}v.4M${ox+p.b} ${cy+1.3}v.4`)+t(ox+p.b/2,cy+2.15,'boy '+sayi(u.v[1])+' mm')
  +c(`M${ox+p.b+.35} ${cy-p.c/2}h.4M${ox+p.b+.35} ${cy+p.c/2}h.4M${ox+p.b+.55} ${cy-p.c/2}V${cy+p.c/2}`)+t(ox+p.b+1.35,cy+.2,sayi(u.v[0]))
  +(u.v[2]?c(`M${bx-p.k/2} ${cy-1.6}h${p.k}M${bx-p.k/2} ${cy-1.8}v.4M${bx+p.k/2} ${cy-1.8}v.4`)+t(bx,cy-1.95,sayi(u.v[2])):'')+'</svg>';
}
function vidaGercek(u,pxmm){const id='m'+CNO++,p=vidaParca(u.v,u.a,id),e=p.en+.2,h=p.k+.2;return `<svg style="width:${(e*pxmm).toFixed(1)}px;height:${(h*pxmm).toFixed(1)}px" viewBox="${p.x0-.1} -.1 ${e} ${h}" role="img" aria-label="Gerçek boyda vida"><defs>${metal(id,/altın/i.test(u.a))}</defs>${p.s}</svg>`}
function camResmi(u){
  const id='c'+CNO++,[ad,oz]=u.r,[r1,r2]=ad.split('/').map(x=>RENK[x]||'#888'),L='M8 34C6 16 22 7 50 7s43 8 42 26c-1 22-18 33-42 33S10 56 8 34z';
  const dg=/degrade/.test(oz),ay=/aynalı/.test(oz),ya=/yarım/.test(oz),ke=/kesik/.test(oz);
  const st=ke?`<stop offset=".5" stop-color="${r1}"/><stop offset=".5" stop-color="${r1}" stop-opacity=".18"/>`:r2?`<stop offset=".1" stop-color="${r1}"/><stop offset=".95" stop-color="${r2}"/>`:dg?`<stop offset=".1" stop-color="${r1}"/><stop offset="1" stop-color="${r1}" stop-opacity=".16"/>`:`<stop stop-color="${r1}"/><stop offset="1" stop-color="${r1}"/>`;
  return `<svg class="gor" viewBox="-6 0 112 74" role="img" aria-label="${u.a}"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${st}</linearGradient><linearGradient id="${id}y" x1="0" y1="0" x2="1" y2="${ya?0.2:1}"><stop offset=".15" stop-color="#fff" stop-opacity="0"/><stop offset=".38" stop-color="#fff" stop-opacity="${ay?.75:.28}"/><stop offset=".52" stop-color="#fff" stop-opacity="0"/><stop offset=".72" stop-color="#fff" stop-opacity="${ay?.5:0}"/><stop offset=".9" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><path d="${L}" fill="url(#${id})" opacity=".92"/><path d="${L}" fill="url(#${id}y)"/><path d="${L}" fill="none" stroke="#33413f" stroke-opacity=".35"/></svg>`;
}
