// Animated lesson pictures: boxes that appear, change and move between columns, one frame at a time.
// The content is in 05_lakehouse/pictures.json. A picture is {title, cols, remember, f: [[sentence, code, [ops]], ...]}.
// ops:  "+COL ID STYLE label"  add a box      "~ID STYLE [label]"  change it      "-ID"  remove it
//       "=ID COL"              move it        ">FROM TO"          send a dot from one box to another
// STYLE: file ok bad old hot wait note k0 k1 k2 k3
window.Pictures = (() => {
  const at = {}, data = {};                 // picture key -> current frame / definition (kept when the page redraws)
  let timer = null, playing = '';
  const W = 1000, TOP = 46, ROW = 44, H = 36;
  const esc = s => String(s ?? '').replace(/[&<>]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;'}[c]));
  const rich = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>');

  // Where a book discusses a picture: {pages: ["10-11", "45"], note, url}. Without url it is the Delta book, whose PDF page is 26 higher than the printed one; with url the numbers are PDF pages.
  const bookref = b => !b ? '' : `<p class="bookref">📖 ${b.pages.length ? 'In the book: ' + b.pages.map(r => `<a href="${b.url || '/book'}#page=${parseInt(r, 10) + (b.url ? 0 : 26)}" target="_blank">p. ${esc(r.replace('-', '–'))}</a>`).join(', ') + '. ' : ''}${esc(b.note)}</p>`;

  function state(pic, upto) {               // replay every op up to this frame
    let items = [], fresh = new Set(), flights = [];
    pic.f.slice(0, upto + 1).forEach(([, , ops = []], n) => {
      const now = n === upto;
      for (const op of ops) {
        const kind = op[0], [a, b, c, ...rest] = op.slice(1).split(' ');
        const find = id => items.find(i => i.id === id);
        if (kind === '+') { items.push({col: +a, id: b, style: c, label: rest.join(' ')}); if (now) fresh.add(b); }
        else if (kind === '~' && find(a)) { const it = find(a), label = [c, ...rest].filter(x => x !== undefined).join(' '); it.style = b; if (label) it.label = label; if (now) fresh.add(a); }
        else if (kind === '-') items = items.filter(i => i.id !== a);
        else if (kind === '=' && find(a)) { const it = find(a); items = items.filter(i => i !== it); items.push({...it, col: +b}); if (now) fresh.add(a); }
        else if (kind === '>' && now) flights.push([a, b]);
      }
    });
    const used = pic.cols.map(() => 0);
    const w = W / pic.cols.length;
    items = items.map(i => ({...i, x: i.col * w + 8, y: TOP + used[i.col]++ * ROW, w: w - 16}));
    return {items, fresh, flights};
  }
  const height = pic => TOP + ROW * Math.max(1, ...pic.f.map((_, n) => { const s = state(pic, n); return Math.max(0, ...pic.cols.map((__, c) => s.items.filter(i => i.col === c).length)); })) + 6;

  function draw(key, animate) {
    const host = document.querySelector(`.picture[data-pic="${key}"]`), pic = data[key];
    if (!host || !pic) return;
    const n = at[key] || 0, [say, code] = pic.f[n], {items, fresh, flights} = state(pic, n);
    host.querySelector('.picsay').innerHTML = `<b>${n + 1} of ${pic.f.length}.</b> ${rich(say)}`;
    const box = host.querySelector('.piccode'); box.textContent = code || ''; box.style.visibility = code ? '' : 'hidden';
    host.querySelector('[data-p="back"]').disabled = !n;
    host.querySelector('[data-p="next"]').disabled = n === pic.f.length - 1;
    host.querySelector('[data-p="play"]').textContent = playing === key ? '⏸ Pause' : '▶ Play';
    const svg = d3.select(host.querySelector('svg')), ms = animate ? 600 : 0;
    const g = svg.select('.items').selectAll('g.item').data(items, d => d.id);
    g.exit().interrupt().transition().duration(ms / 2).attr('opacity', 0).remove();
    const enter = g.enter().append('g').attr('class', 'item').attr('transform', d => `translate(${d.x},${d.y - (animate ? 14 : 0)})`).attr('opacity', 0);
    enter.append('rect').attr('height', H).attr('rx', 8);
    enter.append('text').attr('y', H / 2 + 5);
    const all = enter.merge(g);
    all.attr('class', d => `item p-${d.style}${fresh.has(d.id) ? ' fresh' : ''}`);
    all.interrupt().transition().duration(ms).attr('opacity', 1).attr('transform', d => `translate(${d.x},${d.y})`);
    all.select('rect').attr('width', d => d.w);
    all.select('text').attr('x', d => d.w / 2).text(d => d.label)
      .attr('textLength', d => d.label.length * 8.4 > d.w - 14 ? d.w - 14 : null).attr('lengthAdjust', 'spacingAndGlyphs');
    const fly = svg.select('.fly'); fly.selectAll('*').interrupt().remove();
    if (animate) flights.forEach(([from, to], i) => {
      const a = items.find(x => x.id === from), b = items.find(x => x.id === to);
      if (!a || !b) return;
      fly.append('circle').attr('r', 7).attr('cx', a.x + a.w / 2).attr('cy', a.y + H / 2).attr('opacity', 0)
        .transition().delay(ms + i * 140).duration(0).attr('opacity', 1)
        .transition().duration(800).attr('cx', b.x + b.w / 2).attr('cy', b.y + H / 2)
        .transition().duration(150).attr('opacity', 0).remove();
    });
  }

  function step(key, to, animate = true) { at[key] = Math.max(0, Math.min(data[key].f.length - 1, to)); draw(key, animate); }
  function stop() { clearTimeout(timer); timer = null; const was = playing; playing = ''; if (was) draw(was, false); }
  function tick(key) {
    if ((at[key] || 0) >= data[key].f.length - 1) return stop();
    step(key, (at[key] || 0) + 1);
    timer = setTimeout(() => tick(key), 2200 + data[key].f[at[key]][0].length * 28);
  }

  // Draw every picture into `host`. keys must stay the same between redraws, so the frame you were on is kept.
  function mount(host, key, pictures) {
    if (!window.d3) { host.innerHTML = '<p class="sub">The pictures need an internet connection (for the D3 library).</p>'; return; }
    host.innerHTML = pictures.map((pic, i) => {
      const k = `${key}:${i}`; data[k] = pic;
      const w = W / pic.cols.length;
      return `<div class="picture" data-pic="${k}"><h3>🎬 ${esc(pic.title)}</h3>
        <div class="picbar"><button class="ghost" data-p="back">← Back</button><button data-p="next">Next →</button><button class="ghost" data-p="play">▶ Play</button></div>
        <div class="picsay"></div><pre class="piccode"></pre>
        <svg viewBox="0 0 ${W} ${height(pic)}" role="img" aria-label="${esc(pic.title)}">${pic.cols.map((c, j) => `<rect class="piccol" x="${j * w + 3}" y="2" width="${w - 6}" height="${height(pic) - 4}" rx="10"></rect><text class="pichead" x="${j * w + w / 2}" y="28">${esc(c)}</text>`).join('')}<g class="items"></g><g class="fly"></g></svg>
        ${pic.remember ? `<p class="picremember"><b>Remember:</b> ${rich(pic.remember)}</p>` : ''}${bookref(pic.book)}</div>`;
    }).join('');
    pictures.forEach((_, i) => draw(`${key}:${i}`, false));
  }

  document.addEventListener('click', e => {
    const b = e.target.closest('.picture [data-p]');
    if (!b) return;
    const key = b.closest('.picture').dataset.pic, n = at[key] || 0;
    if (b.dataset.p === 'play') {
      if (playing === key) return stop();
      stop(); playing = key;
      step(key, n >= data[key].f.length - 1 ? 0 : n, false);
      timer = setTimeout(() => tick(key), 1800);
    } else { stop(); step(key, n + (b.dataset.p === 'next' ? 1 : -1), b.dataset.p === 'next'); }
  });
  return {mount};
})();
