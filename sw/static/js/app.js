'use strict';
document.addEventListener('DOMContentLoaded', function() {

  // Toast using Toastify
  window.toast = function(msg, type) {
    var bg = type === 'error' ? '#c0392b' : '#2d6a4f';
    Toastify({
      text: msg,
      duration: 3000,
      close: true,
      gravity: "top",
      position: "right",
      stopOnFocus: true,
      style: {
        background: bg,
        borderRadius: "10px",
        boxShadow: "0 10px 30px rgba(0,0,0,0.15)"
      }
    }).showToast();
  };

  // Alert close
  document.querySelectorAll('.alert-close').forEach(function(b) {
    b.addEventListener('click', function() {
      var a = b.closest('.alert');
      a.style.opacity = '0'; a.style.transform = 'translateX(-8px)'; a.style.transition = '.3s';
      setTimeout(function() { a.remove(); }, 300);
    });
  });

  // Mobile menu
  var mob = document.querySelector('.mob-btn');
  var menu = document.getElementById('mob-menu');
  if (mob && menu) {
    mob.addEventListener('click', function() {
      var open = menu.style.display === 'block';
      menu.style.display = open ? 'none' : 'block';
      mob.textContent = open ? '☰' : '✕';
    });
  }

  // Gallery thumbs
  var mainImg = document.getElementById('gallery-main-img');
  document.querySelectorAll('.g-thumb').forEach(function(th) {
    th.addEventListener('click', function() {
      document.querySelectorAll('.g-thumb').forEach(function(x) { x.classList.remove('active'); });
      th.classList.add('active');
      if (mainImg) {
        mainImg.style.opacity = '0'; mainImg.style.transform = 'scale(.97)';
        mainImg.style.transition = 'opacity .2s, transform .2s';
        setTimeout(function() { mainImg.src = th.dataset.src; mainImg.style.opacity = '1'; mainImg.style.transform = 'scale(1)'; }, 200);
      }
    });
  });

  // Image zoom
  var gm = document.querySelector('.gallery-main');
  if (gm) {
    gm.addEventListener('mousemove', function(e) {
      var img = gm.querySelector('img'); if (!img) return;
      var r = gm.getBoundingClientRect();
      img.style.transformOrigin = ((e.clientX-r.left)/r.width*100)+'% '+((e.clientY-r.top)/r.height*100)+'%';
      img.style.transform = 'scale(1.5)'; img.style.transition = 'transform .3s';
    });
    gm.addEventListener('mouseleave', function() {
      var img = gm.querySelector('img'); if (img) img.style.transform = 'scale(1)';
    });
  }

  // Qty selectors
  document.querySelectorAll('.qty-wrap').forEach(function(w) {
    var inp = w.querySelector('.qty-inp');
    var max = parseInt(inp ? (inp.dataset.max || 99) : 99);
    var minus = w.querySelector('[data-action="minus"]');
    var plus = w.querySelector('[data-action="plus"]');
    if (minus) minus.addEventListener('click', function() { var v=parseInt(inp.value); if(v>1) inp.value=v-1; });
    if (plus) plus.addEventListener('click', function() { var v=parseInt(inp.value); if(v<max) inp.value=v+1; });
    if (inp) inp.addEventListener('change', function() {
      var v=parseInt(inp.value); if(isNaN(v)||v<1) v=1; if(v>max) v=max; inp.value=v;
    });
  });

  // Quick add to cart (AJAX)
  document.querySelectorAll('.pc-qadd').forEach(function(btn) {
    btn.addEventListener('click', function(e) {
      e.preventDefault();
      var pid = btn.dataset.pid;
      var orig = btn.textContent;
      btn.textContent = 'Adding...'; btn.disabled = true;
      var fd = new FormData();
      fd.append('quantity', '1');
      fd.append('csrfmiddlewaretoken', getCSRF());
      fetch('/cart/add/'+pid+'/', {method:'POST',headers:{'X-Requested-With':'XMLHttpRequest','X-CSRFToken':getCSRF()},body:fd})
        .then(function(r){return r.json();})
        .then(function(d){
          toast(d.message || 'Added to cart!', d.status || 'ok');
          var badge = document.querySelector('.cart-badge');
          if (badge && d.count !== undefined) { badge.textContent = d.count; badge.style.display = d.count>0?'flex':'none'; }
          if (d.status !== 'error') {
            btn.textContent = 'Added ✓';
            setTimeout(function(){btn.textContent=orig;btn.disabled=false;},2000);
          } else {
            btn.textContent = 'Error';
            setTimeout(function(){btn.textContent=orig;btn.disabled=false;},2000);
          }
        }).catch(function(){btn.textContent=orig;btn.disabled=false;});
    });
  });

  // Wishlist toggle (AJAX)
  document.querySelectorAll('.wish-btn[data-pid]').forEach(function(btn) {
    btn.addEventListener('click', function(e) {
      e.preventDefault();
      fetch('/wishlist/toggle/'+btn.dataset.pid+'/', {method:'POST',headers:{'X-Requested-With':'XMLHttpRequest','X-CSRFToken':getCSRF()}})
        .then(function(r){return r.json();})
        .then(function(d){
          var sp = btn.querySelector('span');
          if (d.in_wishlist) { btn.classList.add('active'); if(sp) sp.textContent='♥'; toast('Added to wishlist!','ok'); }
          else { btn.classList.remove('active'); if(sp) sp.textContent='♡'; toast('Removed from wishlist.','ok'); }
        });
    });
  });

  // Auto-submit sort
  var sortSel = document.querySelector('.sort-sel');
  if (sortSel) {
    sortSel.addEventListener('change', function() {
      var url = new URL(window.location.href);
      url.searchParams.set('sort', sortSel.value);
      url.searchParams.delete('page');
      window.location.href = url.toString();
    });
  }

  // Filter form auto-submit
  var ff = document.getElementById('filter-form');
  if (ff) {
    var pt;
    ff.querySelectorAll('input[type="number"]').forEach(function(i) {
      i.addEventListener('input', function() { clearTimeout(pt); pt = setTimeout(function(){ff.submit();},700); });
    });
    ff.querySelectorAll('input[type="checkbox"],input[type="radio"]').forEach(function(i) {
      i.addEventListener('change', function() { ff.submit(); });
    });
  }

  // Star rating
  var slabels = document.querySelectorAll('.star-inp label');
  slabels.forEach(function(lb) {
    lb.addEventListener('mouseenter', function() {
      var v = parseInt(lb.getAttribute('for').replace('star-',''));
      slabels.forEach(function(l){ l.style.color = parseInt(l.getAttribute('for').replace('star-',''))<=v?'var(--gold)':'var(--sand)'; });
    });
    lb.addEventListener('mouseleave', function() {
      var checked = document.querySelector('.star-inp input:checked');
      var cv = checked ? parseInt(checked.value) : 0;
      slabels.forEach(function(l){ l.style.color = parseInt(l.getAttribute('for').replace('star-',''))<=cv?'var(--gold)':'var(--sand)'; });
    });
  });

  // Scroll to Top
  var btt = document.createElement('button');
  btt.className = 'btt-btn';
  btt.innerHTML = '↑';
  document.body.appendChild(btt);
  window.addEventListener('scroll', function() {
    if (window.scrollY > 400) btt.classList.add('vis');
    else btt.classList.remove('vis');
  });
  btt.addEventListener('click', function() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  // Sticky Cart for mobile
  var sc = document.querySelector('.nav-btn[title="Cart"]');
  if (sc && window.innerWidth < 768) {
    window.addEventListener('scroll', function() {
      if (window.scrollY > 500) sc.classList.add('sticky-cart');
      else sc.classList.remove('sticky-cart');
    });
  }

  // Navbar hide on scroll
  var nav = document.querySelector('.navbar');
  var lastY = 0;
  var ns = document.createElement('style');
  ns.textContent = '.navbar{transition:transform .3s}.nav-hide{transform:translateY(-100%)}';
  document.head.appendChild(ns);
  window.addEventListener('scroll', function(){
    var y = window.scrollY;
    if (y > 150 && y > lastY) nav && nav.classList.add('nav-hide');
    else nav && nav.classList.remove('nav-hide');
    lastY = y;
  }, {passive:true});

  function getCSRF() {
    var bodyCsrf = document.body.dataset.csrf;
    if (bodyCsrf && bodyCsrf.length > 30) return bodyCsrf;
    
    var t = document.querySelector('[name=csrfmiddlewaretoken]');
    if (t && t.value && t.value.length > 30) return t.value;
    
    var name = 'csrftoken';
    var cookieValue = '';
    if (document.cookie && document.cookie !== '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
  }
});
