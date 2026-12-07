/* ===== KENYA JIOMARA · extras ===== */
(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* A · polvo de estrellas en la portada */
  (function(){
    var cv = document.querySelector('.kj-stardust'); if(!cv) return;
    var ctx = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1), W, H, P = [], vis = true, raf = 0;
    function size(){ W = cv.clientWidth; H = cv.clientHeight; cv.width = W*dpr; cv.height = H*dpr; ctx.setTransform(dpr,0,0,dpr,0,0); }
    function mk(){ return {x:Math.random()*W, y:Math.random()*H, r:.5+Math.random()*1.7, v:4+Math.random()*10, p:Math.random()*6.28, s:.6+Math.random()*1.6, g:Math.random()<.7}; }
    size(); var n = innerWidth < 600 ? 46 : 80; for(var i=0;i<n;i++) P.push(mk());
    function draw(t){
      ctx.clearRect(0,0,W,H);
      for(var i=0;i<P.length;i++){
        var q = P[i], a = .25 + .75*Math.pow(.5 + .5*Math.sin(t/1000*q.s + q.p), 3);
        if(!reduce){ q.y -= q.v/60; q.x += Math.sin(t/2400 + q.p)*.12; if(q.y < -6){ q.y = H + 6; q.x = Math.random()*W; } }
        var c = q.g ? '255,226,150' : '255,252,240';
        var gr = ctx.createRadialGradient(q.x,q.y,0,q.x,q.y,q.r*4);
        gr.addColorStop(0,'rgba('+c+','+a+')'); gr.addColorStop(1,'rgba('+c+',0)');
        ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(q.x,q.y,q.r*4,0,6.283); ctx.fill();
        if(q.r > 1.6 && a > .8){ ctx.strokeStyle='rgba('+c+','+(a-.55)+')'; ctx.lineWidth=.6; ctx.beginPath(); ctx.moveTo(q.x-q.r*5,q.y); ctx.lineTo(q.x+q.r*5,q.y); ctx.moveTo(q.x,q.y-q.r*5); ctx.lineTo(q.x,q.y+q.r*5); ctx.stroke(); }
      }
      if(!reduce && vis && !document.hidden) raf = requestAnimationFrame(draw);
    }
    new IntersectionObserver(function(e){ vis = e[0].isIntersecting; cancelAnimationFrame(raf); if(vis) raf = requestAnimationFrame(draw); }).observe(cv);
    document.addEventListener('visibilitychange', function(){ cancelAnimationFrame(raf); if(!document.hidden && vis) raf = requestAnimationFrame(draw); });
    addEventListener('resize', size, {passive:true});
    raf = requestAnimationFrame(draw);
  })();

  /* Regalos: pestañas */
  var tabs = document.querySelectorAll('.kj-tab');
  tabs.forEach(function(b){ b.addEventListener('click', function(){
    tabs.forEach(function(x){ x.classList.toggle('on', x===b); x.setAttribute('aria-selected', x===b); });
    document.querySelectorAll('.kj-pane').forEach(function(p){ p.classList.toggle('on', p.dataset.pane===b.dataset.tab); });
    if(window.ScrollTrigger) ScrollTrigger.refresh();
    dispatchEvent(new Event('scroll'));
  }); });

  /* Copiar */
  function copy(t){
    if(navigator.clipboard && isSecureContext) return navigator.clipboard.writeText(t);
    return new Promise(function(ok){ var a=document.createElement('textarea'); a.value=t; a.setAttribute('readonly',''); a.style.position='fixed'; a.style.opacity='0';
      document.body.appendChild(a); a.select(); a.setSelectionRange(0,99); try{document.execCommand('copy')}catch(e){} a.remove(); ok(); });
  }
  document.querySelectorAll('.kj-copy').forEach(function(b){ var t0=b.textContent; b.addEventListener('click', function(){
    copy(b.dataset.copy).then(function(){ b.textContent='¡Copiado!'; b.classList.add('ok'); setTimeout(function(){ b.textContent=t0; b.classList.remove('ok'); }, 1800); });
  }); });

  /* Mensaje para la XV (llega por WhatsApp a la familia) */
  var mb = document.getElementById('kjMsgBtn');
  if(mb) mb.addEventListener('click', function(){
    var n = document.getElementById('kjMsgNom'), m = document.getElementById('kjMsgTxt');
    if(!m.value.trim()){ m.focus(); return; }
    var txt = 'Mensaje para Keny 💙\n\n' + m.value.trim() + (n.value.trim() ? '\n\n— ' + n.value.trim() : '');
    window.open('https://wa.me/528334416662?text=' + encodeURIComponent(txt), '_blank', 'noopener');
    document.getElementById('kjMsgOk').hidden = false;
  });

  /* Menú */
  var btn = document.getElementById('kjMenuBtn'), menu = document.getElementById('kjMenu'), x = document.getElementById('kjMenuX');
  function cerrar(){ menu.classList.remove('open'); btn.setAttribute('aria-expanded','false'); setTimeout(function(){ menu.hidden = true; }, 450); }
  if(btn){
    btn.addEventListener('click', function(){ stopAuto(); menu.hidden = false; requestAnimationFrame(function(){ menu.classList.add('open'); }); btn.setAttribute('aria-expanded','true'); });
    x.addEventListener('click', cerrar);
    menu.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', function(e){
      e.preventDefault(); var t = document.querySelector(a.getAttribute('href')); cerrar();
      if(t) setTimeout(function(){ t.scrollIntoView({behavior:'smooth', block:'start'}); }, 200);
    }); });
  }

  /* Recorrido automático (se detiene para siempre al primer toque) */
  var autoOn = false, stopped = false, rafA = 0, acc = 0, t0 = 0, last = 0;
  function stopAuto(){ stopped = true; autoOn = false; cancelAnimationFrame(rafA); }
  window.kjStopAuto = stopAuto;
  ['wheel','touchstart','pointerdown','keydown'].forEach(function(ev){ addEventListener(ev, function(){ if(autoOn) stopAuto(); }, {passive:true, capture:true}); });
  function slowZone(){
    var y = innerHeight*.5;
    return [].some.call(document.querySelectorAll('.hero,#k-galeria'), function(el){ var r = el.getBoundingClientRect(); return r.top < y && r.bottom > y; });
  }
  function step(t){
    if(!autoOn) return;
    if(document.hidden){ last = t; rafA = requestAnimationFrame(step); return; }
    var dt = Math.min(.05, (t - (last || t))/1000); last = t;
    var ease = Math.min(1, (t - t0)/1000), v = (slowZone() ? 22 : 37) * ease;
    acc += v*dt; var px = Math.floor(acc);
    if(px >= 1){ acc -= px; var y0 = scrollY; window.scrollTo(0, y0 + px); if(scrollY + innerHeight >= document.documentElement.scrollHeight - 2){ stopAuto(); return; } }
    rafA = requestAnimationFrame(step);
  }
  function startAuto(){
    if(stopped || reduce || location.hash || /[?&]noauto/.test(location.search)) return;
    autoOn = true; t0 = performance.now(); last = 0; rafA = requestAnimationFrame(step);
  }

  /* Al abrir el sobre: menú visible + recorrido */
  var env = document.getElementById('envelope-screen'), shown = false;
  function opened(){ if(shown) return; shown = true; if(btn) btn.classList.add('show'); setTimeout(startAuto, 2500); }
  function check(){ if(!env || !document.body.contains(env) || getComputedStyle(env).display === 'none' || getComputedStyle(env).visibility === 'hidden' || +getComputedStyle(env).opacity < .05) opened(); else setTimeout(check, 400); }
  check();
})();
