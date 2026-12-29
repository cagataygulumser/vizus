/* /p/android.html: Android cihazda Google Play'i bir kez kendiliğinden açar. kaynak/android-test/ekle.py üretir, elle değiştirme */
(function(){
 if(!/Android/i.test(navigator.userAgent))return;
 try{if(sessionStorage.getItem('vizus-play'))return;sessionStorage.setItem('vizus-play','1');}catch(e){return;}
 var k=(/[?&]k=([a-z0-9]{1,20})(?:&|$)/.exec(location.search)||[])[1];
 setTimeout(function(){location.href="https://play.google.com/store/apps/details?id=com.gulumser.vizus"+'&referrer='+encodeURIComponent('utm_source=vizus_site&utm_medium=site-android'+(k?'&utm_campaign='+k:''));},500);
})();
