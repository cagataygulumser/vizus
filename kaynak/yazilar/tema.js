// Canlı temaya dört küçük değişiklik (dene.js aynısını uygular; Blogger tema düzenleyicisinde de çalışır).
// Kullanım: yaziTema(tema metni) -> yeni metin. Değişiklik zaten varsa dokunmaz, aranan yer tek değilse hata verir.
function yaziTema(t,DIL,NAV){
 function tek(e,y){var n=t.split(e).length-1;if(n!==1)throw Error(n+' kez: '+e.slice(0,60));t=t.replace(e,function(){return y});}
 if(t.indexOf("['yazi',")<0)tek('const attrs=classify(location.pathname),',DIL);
 if(t.indexOf("class='yazi-en'")<0){
  var i=t.indexOf("<header class='ust kabuk-en'>"),j=t.indexOf("<a data-yol='/p/support.html'",i),k=t.indexOf('</nav>',i);
  if(i<0||j<0||j>k)throw Error('İngilizce menü bulunamadı');t=t.slice(0,j)+NAV+t.slice(j);
  i=t.indexOf("<footer class='alt kabuk-en'>");j=t.indexOf("<a href='/p/whats-new.html'>",i);
  if(i<0||j<0||j-i>3000)throw Error('İngilizce alt bilgi bulunamadı');t=t.slice(0,j)+"<span class='yazi-en'><a href='/p/articles.html'>Articles</a> &#183; </span>"+t.slice(j);
  // Yazı stilleri yalnız yazı sayfasında basılır; gizleme kuralı her sayfada basılan ana stile konur.
  tek('html[lang=ko] main{word-break:keep-all}','html:not([lang=en]) .yazi-en{display:none!important}html[lang=ko] main{word-break:keep-all}');
 }
 // Paylaşım görseli: yazının ilk görseli (kapak .jpg). Yalnız Blogger tema düzenleyicisindeki kaynakta bulunur.
 var g="<b:else/><meta content='https://cagataygulumser.github.io/vizus/img/paylasim-en.jpg' property='og:image'/></b:if>";
 if(t.indexOf('vizus-yazi-kapak')<0&&t.indexOf(g)>=0)tek(g,"<b:elseif cond='data:view.isPost and data:blog.postImageUrl'/><!-- vizus-yazi-kapak --><meta expr:content='data:blog.postImageUrl' property='og:image'/>"+g);
 return t;
}
if(typeof module!=='undefined')module.exports=yaziTema;
