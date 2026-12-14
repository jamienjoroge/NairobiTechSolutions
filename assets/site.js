(function(){
  // Mobile menu
  var btn=document.querySelector('.menu-btn'), nav=document.getElementById('nav');
  if(btn&&nav){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o?'true':'false');});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');btn.setAttribute('aria-expanded','false');btn.focus();}});}

  // Time-zone strip
  var cells=document.querySelectorAll('[data-tz]');
  function tick(){
    cells.forEach(function(c){
      try{c.textContent=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:c.getAttribute('data-tz')}).format(new Date());}catch(e){}
    });
  }
  if(cells.length){tick();setInterval(tick,30000);}

  // Contact form (Netlify Forms, AJAX)
  var form=document.querySelector('form.contact');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var msg=form.querySelector('.form-msg');
      var data=new URLSearchParams(new FormData(form)).toString();
      msg.className='form-msg';msg.textContent='Sending…';
      fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:data})
        .then(function(r){if(!r.ok)throw new Error(r.status);
          form.reset();msg.className='form-msg ok';
          if(location.hostname.indexOf('claude')<0){location.href=form.getAttribute('action')||'/thanks/';return;}
          msg.textContent='Thanks, your brief is in. We reply within one working day.';})
        .catch(function(){msg.className='form-msg';
          msg.textContent='The form could not send from here. Please email '+form.getAttribute('data-email')+' instead.';});
    });
  }
})();
/* GA4: count price reveals (only fires if analytics consent was given and gtag exists) */
document.addEventListener('toggle',function(e){var d=e.target;if(d&&d.matches&&d.matches('details.reveal')&&d.open&&typeof window.gtag==='function'){window.gtag('event','price_reveal',{offer:d.getAttribute('data-offer')||''});}},true);
/* GA4: count WhatsApp taps (consent-gated: only fires when gtag exists) */
document.addEventListener('click',function(e){var a=e.target&&e.target.closest?e.target.closest('a[href^="https://wa.me/"]'):null;if(a&&typeof window.gtag==='function'){window.gtag('event','whatsapp_click',{placement:a.hasAttribute('data-wa')?'floating':'inline',page:location.pathname});}});
