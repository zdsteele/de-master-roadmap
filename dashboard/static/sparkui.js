// "What to look for in the Spark UI": real screenshots with one highlight at a time, so you know where to look.
// The content is in 05_lakehouse/spark_ui.json: [{title, img, w, h, steps: [[x, y, w, h, sentence], ...]}] per lesson.
window.SparkShots = (() => {
  const at = {}, data = {};
  const rich = s => s.replace(/[&<>]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;'}[c])).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>');

  function draw(key, smooth) {
    const host = document.querySelector(`[data-shot="${key}"]`), shot = data[key], n = at[key] || 0;
    const [x, y, w, h, say] = shot.steps[n], view = host.querySelector('.shotview'), canvas = host.querySelector('.shotcanvas');
    const scale = Math.min(1, Math.max(0.75, view.clientWidth / shot.w));      // never so small that the text is unreadable
    canvas.style.width = `${shot.w * scale}px`;
    const mark = canvas.querySelector('.shotmark');
    mark.style.left = `${100 * (x - 4) / shot.w}%`; mark.style.top = `${100 * (y - 3) / shot.h}%`;
    mark.style.width = `${100 * (w + 8) / shot.w}%`; mark.style.height = `${100 * (h + 6) / shot.h}%`;
    host.querySelector('.shotsay').innerHTML = `<b>${n + 1} of ${shot.steps.length}.</b> ${rich(say)}`;
    host.querySelector('[data-s="-1"]').disabled = !n;
    host.querySelector('[data-s="1"]').disabled = n === shot.steps.length - 1;
    const seen = view.clientWidth;      // keep the row labels on the left in view unless the box is off the right edge
    const left = (x + Math.min(w, 200)) * scale <= seen ? 0 : Math.min((x + w / 2) * scale - seen / 2, x * scale - 12);
    view.scrollTo({left, top: (y + h / 2) * scale - view.clientHeight / 2, behavior: smooth ? 'smooth' : 'auto'});
  }

  function mount(host, key, shots) {
    host.innerHTML = shots.map((shot, i) => {
      const k = `${key}:${i}`; data[k] = shot;
      return `<div class="picture" data-shot="${k}"><h3>🔍 Spark UI: ${rich(shot.title)}</h3>
        <div class="ops"><button class="ghost" data-s="-1">← Back</button><button data-s="1">Next →</button></div>
        <p class="shotsay"></p>
        <div class="shotview"><div class="shotcanvas"><img src="/static/sparkui/${shot.img}" width="${shot.w}" height="${shot.h}" alt="Screenshot of the Spark UI"><div class="shotmark"></div></div></div></div>`;
    }).join('');
    shots.forEach((_, i) => draw(`${key}:${i}`, false));
    host.onclick = e => {
      const move = e.target.dataset.s, box = e.target.closest('[data-shot]');
      if (!move || !box) return;
      const k = box.dataset.shot;
      at[k] = Math.max(0, Math.min(data[k].steps.length - 1, (at[k] || 0) + Number(move)));
      draw(k, true);
    };
  }
  return {mount};
})();
