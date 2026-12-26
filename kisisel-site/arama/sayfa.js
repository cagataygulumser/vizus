let at='',an=20,as_='';const SQ=['göz seğirmesi','progresif cam','kontakt lens','kuru göz','miyopi','güneş gözlüğü','katarakt','ehliyet','antirefle','astigmat'];
const arama=q=>{as_=q;const o=$('as');if(!q.trim()){o.innerHTML='<p class=anot>Sık arananlar</p><div class=kl style="justify-content:flex-start">'+SQ.map(x=>`<a href="/search?q=${encodeURIComponent(x)}">${x}</a>`).join('')+'</div>';return}
const s=ara(q),W=s.W,say={'':s.r.length+s.a.length,v:0,r:0,h:0,a:s.a.length};s.r.forEach(x=>say[x[3]]++);if(at&&!say[at])at='';
const y=at=='a'?[]:s.r.filter(x=>!at||x[3]==at),a=at&&at!='a'?[]:s.a.slice(0,at?99:6);
const sv=x=>`<a class=ys href="${yol(x)}">${kr(x)}<span>${ust(x)}<b class=bs>${vur(x[0],W)}</b><p>${vur(x[6],W)}</p></span></a>`;
o.innerHTML=(s.dz?`<p class=anot>Yazdığınız sözcükle sonuç çıkmadı. <b>${es(s.dz)}</b> için sonuçlar gösteriliyor.</p>`:'')+(!say['']?'<p class=anot>Sonuç çıkmadı. Daha kısa ya da başka bir sözcük deneyin. Sık arananlar:</p><div class=kl style="justify-content:flex-start">'+SQ.map(x=>`<a href="/search?q=${encodeURIComponent(x)}">${x}</a>`).join('')+'</div>':
`<div class=at role=group aria-label="Sonuç türü">${[['','Hepsi'],['v','Videolar'],['r','Rehberler'],['h','Haberler'],['a','Araçlar']].map(z=>`<button type=button data-t="${z[0]}" aria-pressed=${z[0]==at}${say[z[0]]?'':' disabled'}>${z[1]} <span>${say[z[0]]}</span></button>`).join('')}</div>`+
(s.yakin&&y.length?'<p class=anot>Yazdığınız sözcüklerin hepsini içeren yazı çıkmadı. En yakın sonuçlar:</p>':'')+
(a.length?`<h2 class=ab>Araçlar</h2><div class=ag style="margin-bottom:34px">${a.map(x=>`<a class="kart as" href="/p/${x[1]}.html"><b>${vur(x[0],W)}</b>${x[2]?`<small>${vur(x[2],W)}</small>`:''}</a>`).join('')}</div>`:'')+
(y.length?`<h2 class=ab>${y.length} ${at=='v'?'videolu yazı':at=='h'?'haber':at=='r'?'rehber':'yazı'}</h2><div class="kart yl ls">${y.slice(0,an).map(sv).join('')}</div>${y.length>an?'<p class=alt><button type=button class=dg data-d=1>Daha fazla gösterin</button></p>':''}`:''))};
let az;$('aq').addEventListener('input',()=>{clearTimeout(az);az=setTimeout(()=>{if(!D)return;at='';an=20;const v=$('aq').value;arama(v);try{history.replaceState(null,'',v.trim()?'/search?q='+encodeURIComponent(v.trim()):'/search#ara')}catch(e){}},140)});
$('aq').form.addEventListener('submit',e=>{if(D){e.preventDefault();clearTimeout(az);at='';an=20;arama($('aq').value);$('aq').blur()}});
$('as').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.d){an+=20;arama(as_)}else if(b.dataset.t!=null){at=b.dataset.t;an=20;arama(as_)}});
