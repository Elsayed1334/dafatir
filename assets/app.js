(function(){
  // بحث فوري في الصفحة الرئيسية
  var q = document.getElementById('q');
  if (q) {
    var cards = Array.prototype.slice.call(document.querySelectorAll('[data-search]'));
    var sections = Array.prototype.slice.call(document.querySelectorAll('[data-section]'));
    var none = document.getElementById('noresults');
    document.querySelectorAll('.count').forEach(function(c){ c.setAttribute('data-orig', c.textContent); });
    q.addEventListener('input', function(){
      var v = q.value.trim().toLowerCase();
      var shown = 0;
      cards.forEach(function(c){
        var hit = !v || (c.getAttribute('data-search')||'').toLowerCase().indexOf(v) > -1;
        c.style.display = hit ? '' : 'none';
        if (hit) shown++;
      });
      sections.forEach(function(s){
        var any = s.querySelectorAll('[data-search]');
        var visible = Array.prototype.filter.call(any, function(c){ return c.style.display !== 'none'; }).length;
        s.style.display = visible ? '' : 'none';
        var cnt = s.querySelector('.count');
        if (cnt) cnt.textContent = v ? (visible + ' نتيجة') : cnt.getAttribute('data-orig');
      });
      if (none) none.style.display = shown ? 'none' : '';
    });
  }
  // تشغيل الفيديو داخل الصفحة
  document.querySelectorAll('[data-video]').forEach(function(t){
    function play(){
      var id = t.getAttribute('data-video');
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0';
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      f.title = 'فيديو شرح';
      t.parentNode.replaceChild(f, t);
    }
    t.addEventListener('click', play);
    t.addEventListener('keydown', function(ev){ if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); play(); } });
  });
  // أزرار النسخ
  document.querySelectorAll('[data-copy]').forEach(function(b){
    b.addEventListener('click', function(){
      var txt = b.getAttribute('data-copy');
      var done = function(){ var o = b.textContent; b.textContent = 'تم النسخ'; setTimeout(function(){ b.textContent = o; }, 1500); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(done, function(){});
      } else {
        var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select();
        try { document.execCommand('copy'); done(); } catch(e) {}
        document.body.removeChild(ta);
      }
    });
  });
})();
