(function(){
  const tooltip = document.createElement('div');
  tooltip.className = 'cursor-tooltip';
  document.body.appendChild(tooltip);

  let active = null;

  function onEnter(e){
    const el = e.currentTarget;
    const data = el.dataset;
    const lines = [];
    if(data.title){ lines.push(`<div class="title">${escapeHtml(data.title)}</div>`); }
    if(data.author){ lines.push(`<div class="line">Author: ${escapeHtml(data.author)}</div>`); }
    if(data.publisher){ lines.push(`<div class="line">Publisher: ${escapeHtml(data.publisher)}</div>`); }
    if(data.genre){ lines.push(`<div class="line">Genre: ${escapeHtml(data.genre)}</div>`); }
    if(data.available){ lines.push(`<div class="line">Available: ${escapeHtml(data.available)}</div>`); }
    tooltip.innerHTML = lines.join('');
    active = el;
    tooltip.classList.add('visible');
  }

  function onLeave(){
    active = null;
    tooltip.classList.remove('visible');
  }

  function onMove(e){
    if(!active) return;
    const x = e.clientX; const y = e.clientY;
    tooltip.style.left = x + 'px';
    tooltip.style.top = y + 'px';
  }

  function bind(){
    document.querySelectorAll('[data-tooltip="book"]')
      .forEach(card => {
        card.addEventListener('mouseenter', onEnter);
        card.addEventListener('mousemove', onMove);
        card.addEventListener('mouseleave', onLeave);
      });
  }

  function escapeHtml(str){
    return String(str).replace(/[&<>"]+/g, s => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[s]));
  }

  window.addEventListener('DOMContentLoaded', bind);
})();


