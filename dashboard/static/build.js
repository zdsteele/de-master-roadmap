const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const md = text => window.marked ? marked.parse(text) : `<pre>${esc(text)}</pre>`;
const TOKEN = document.querySelector('meta[name=dash-token]').content;
const get = async url => (await fetch(url)).json();
const post = async (url, body) => {
  const r = await fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Dash-Token': TOKEN}, body: JSON.stringify(body)});
  if (r.status === 403) return {error: 'The dashboard restarted. Reload this page.'};
  return r.json();
};

let DATA, design = {tables: [], notes: '', review: null}, linkFrom = null, saveTimer;

/* ---------- checklists ---------- */
const check = item => `<label class="done-box"><input type="checkbox" data-check="${item.id}" ${item.done ? 'checked' : ''}> Done</label>`;

function renderLists() {
  const next = DATA.lakehouse.find(s => !s.done);
  $('lakehouse').innerHTML = `<div class="card gap"><h2>Alongside Delta Lake: The Definitive Guide</h2>
    <div class="sub">Read the matching material, do the exercise, then explain it without notes. Book setup: books/delta_lake_definitive_guide/README.md</div></div>`
    + DATA.lakehouse.map((s, i) => `<div class="card gap ${s === next ? 'hero' : ''}"><div class="hero-top"><b>${i + 1}. ${esc(s.title)}</b>${check(s)}</div>
        <div>${esc(s.do)}</div><div class="sub">Read: ${esc(s.book)}</div></div>`).join('');
  for (const group of ['prompts', 'exercises']) {
    $(group).innerHTML = DATA[group].map(p => `<details class="card gap"><summary>${esc(p.title)} ${p.done ? '✓' : ''}</summary>
      <div class="md">${md(p.question)}</div>
      ${group === 'exercises' ? `<button data-design="${p.id}">Design it</button>` : '<textarea rows="6" style="width:100%" placeholder="Sketch your answer first (not saved)"></textarea>'}
      <details><summary>Show model answer</summary><div class="md">${md(p.answer)}</div></details>${check(p)}</details>`).join('');
  }
}

function showTab(name) {
  for (const b of $('tabs').children) b.className = b.dataset.tab === name ? '' : 'ghost';
  for (const s of document.querySelectorAll('section')) s.hidden = s.id !== name;
  history.replaceState(null, '', '#' + name);
  if (name === 'designer') draw();
}

/* ---------- designer ---------- */
const current = () => $('exercise').value;

function save(delay = 500) {
  clearTimeout(saveTimer);
  const name = current(), body = JSON.parse(JSON.stringify(design));
  saveTimer = setTimeout(async () => {
    const r = await post(`/api/build/design/${name}`, body);
    $('status').textContent = r.error || 'Saved';
  }, delay);
}

async function load() {
  design = await get(`/api/build/design/${current()}`);
  linkFrom = null;
  const exercise = DATA.exercises.find(e => e.id === current());
  $('question').innerHTML = exercise ? md(exercise.question) : '<p>Free design: describe what you are modeling in the notes.</p>';
  $('notes').value = design.notes || '';
  renderTables(); draw(); renderReview();
}

const option = (value, chosen, text = value) => `<option value="${esc(value)}" ${value === chosen ? 'selected' : ''}>${esc(text)}</option>`;

function renderTables() {
  $('tables').innerHTML = design.tables.map((t, i) => `<div class="card gap" data-t="${i}">
    <div class="toolbar"><input data-f="name" value="${esc(t.name)}" placeholder="table name">
      <select data-f="kind">${['fact', 'dimension', 'bridge', 'other'].map(k => option(k, t.kind)).join('')}</select>
      <button class="ghost" data-act="delTable">Delete table</button></div>
    <input data-f="grain" value="${esc(t.grain)}" placeholder="Grain: one row per ..." style="width:100%">
    <table><thead><tr><th>Column</th><th>Type</th><th>Key</th><th>References</th><th></th></tr></thead><tbody>
      ${t.columns.map((c, j) => `<tr data-c="${j}"><td><input data-f="name" value="${esc(c.name)}"></td>
        <td><input data-f="type" value="${esc(c.type)}" style="width:90px"></td>
        <td><select data-f="key">${['', 'PK', 'FK', 'PK,FK'].map(k => option(k, c.key, k || '-')).join('')}</select></td>
        <td><input data-f="ref" value="${esc(c.ref)}" placeholder="table.column" style="width:140px"></td>
        <td><button class="ghost" data-act="delColumn" title="Delete column">✕</button></td></tr>`).join('')}
    </tbody></table><button class="ghost" data-act="addColumn">+ Column</button></div>`).join('');
}

function draw() {
  const W = 230, ROW = 20, HEAD = 30, svg = $('diagram');
  const at = {};
  let width = 600, height = 260;
  design.tables.forEach(t => {
    width = Math.max(width, t.x + W + 40);
    height = Math.max(height, t.y + HEAD + t.columns.length * ROW + 40);
    t.columns.forEach((c, j) => at[`${t.name}.${c.name}`] = {t, y: t.y + HEAD + j * ROW + ROW / 2});
  });
  let lines = '', boxes = '';
  design.tables.forEach((t, i) => {
    t.columns.forEach(c => {
      const to = c.ref && at[c.ref], from = at[`${t.name}.${c.name}`];
      if (!to) return;
      const right = to.t.x >= t.x, x1 = t.x + (right ? W : 0), x2 = to.t.x + (right ? 0 : W), bend = right ? 50 : -50;
      lines += `<path class="link" d="M${x1},${from.y} C${x1 + bend},${from.y} ${x2 - bend},${to.y} ${x2},${to.y}"/><circle class="dot" cx="${x2}" cy="${to.y}" r="4"/>`;
    });
    boxes += `<g data-box="${i}" transform="translate(${t.x},${t.y})"><rect class="box ${esc(t.kind)}" width="${W}" height="${HEAD + t.columns.length * ROW + 6}" rx="8"/>
      <text class="title" x="10" y="20">${esc(t.name || '(unnamed)')} · ${esc(t.kind)}</text>`
      + t.columns.map((c, j) => `<g class="col ${linkFrom && linkFrom[0] === i && linkFrom[1] === j ? 'picked' : ''}" data-col="${j}">
          <rect x="1" y="${HEAD + j * ROW}" width="${W - 2}" height="${ROW}"/><text x="10" y="${HEAD + j * ROW + 14}">${esc(c.key ? c.key + ' ' : '')}${esc(c.name)}</text>
          <text class="type" x="${W - 10}" y="${HEAD + j * ROW + 14}" text-anchor="end">${esc(c.type)}</text></g>`).join('') + '</g>';
  });
  svg.setAttribute('width', width);
  svg.setAttribute('height', height);
  svg.innerHTML = lines + boxes;
}

function addTable() {
  const n = design.tables.length;
  design.tables.push({name: `table_${n + 1}`, kind: n ? 'dimension' : 'fact', grain: '', x: 20 + (n % 4) * 270, y: 20 + Math.floor(n / 4) * 220,
                      columns: [{name: 'id', type: 'bigint', key: 'PK', ref: ''}]});
  renderTables(); draw(); save();
}

function pickColumn(i, j) {
  if (!linkFrom) linkFrom = [i, j];
  else {
    const [a, b] = linkFrom, column = design.tables[a].columns[b];
    if (a !== i) {
      column.ref = `${design.tables[i].name}.${design.tables[i].columns[j].name}`;
      if (!column.key.includes('FK')) column.key = column.key ? 'PK,FK' : 'FK';
      renderTables(); save();
    }
    linkFrom = null;
  }
  draw();
}

$('diagram').addEventListener('pointerdown', e => {
  const box = e.target.closest('[data-box]');
  if (!box) return;
  const i = +box.dataset.box, t = design.tables[i], column = e.target.closest('[data-col]');
  const start = {x: e.clientX, y: e.clientY, tx: t.x, ty: t.y};
  let moved = false;
  const move = m => {
    const dx = m.clientX - start.x, dy = m.clientY - start.y;
    if (Math.abs(dx) + Math.abs(dy) < 4 && !moved) return;
    moved = true;
    t.x = Math.max(0, start.tx + dx); t.y = Math.max(0, start.ty + dy);
    draw();
  };
  const up = () => {
    window.removeEventListener('pointermove', move);
    window.removeEventListener('pointerup', up);
    if (moved) save();
    else if (column) pickColumn(i, +column.dataset.col);
  };
  window.addEventListener('pointermove', move);
  window.addEventListener('pointerup', up);
});

$('tables').addEventListener('input', e => {
  const field = e.target.dataset.f, card = e.target.closest('[data-t]');
  if (!field || !card) return;
  const t = design.tables[card.dataset.t], row = e.target.closest('[data-c]');
  const target = row ? t.columns[row.dataset.c] : t;
  const renamed = field === 'name';
  const before = renamed ? design.tables.flatMap(x => x.columns.map(c => [c, c.ref && c.ref.split('.')])) : [];
  const old = target[field];
  target[field] = e.target.value;
  for (const [c, ref] of before) {                       // keep links when a table or column is renamed
    if (!ref || ref.length !== 2) continue;
    if (!row && ref[0] === old) c.ref = `${e.target.value}.${ref[1]}`;
    if (row && ref[0] === t.name && ref[1] === old) c.ref = `${t.name}.${e.target.value}`;
  }
  draw(); save();
});

$('tables').addEventListener('click', e => {
  const act = e.target.dataset.act;
  if (!act) return;
  const i = +e.target.closest('[data-t]').dataset.t, t = design.tables[i];
  if (act === 'delTable' && !confirm(`Delete table "${t.name}"?`)) return;
  if (act === 'delTable') design.tables.splice(i, 1);
  if (act === 'addColumn') t.columns.push({name: '', type: '', key: '', ref: ''});
  if (act === 'delColumn') t.columns.splice(+e.target.closest('[data-c]').dataset.c, 1);
  linkFrom = null;
  renderTables(); draw(); save();
});

function renderReview() {
  const r = design.review, box = $('reviewBox');
  box.hidden = !r;
  if (!r) return;
  box.innerHTML = `<h2>Review</h2><div class="hero-num"><span>${esc(r.score)}</span> / 10 · ${esc(r.verdict)}</div><p>${esc(r.summary)}</p>
    ${r.strengths.length ? `<b>What works</b><ul>${r.strengths.map(s => `<li>${esc(s)}</li>`).join('')}</ul>` : ''}
    ${r.problems.length ? `<b>Problems</b><table><tbody>${r.problems.map(p => `<tr><td class="sev-${esc(p.severity)}">${esc(p.severity)}</td>
      <td><b>${esc(p.where)}</b><br>${esc(p.issue)}<div class="sub">Fix: ${esc(p.fix)}</div></td></tr>`).join('')}</tbody></table>` : ''}
    <p><b>Next step:</b> ${esc(r.next_step)}</p>`;
}

const reviewBody = () => ({exercise: current(), tables: design.tables, notes: design.notes});

$('reviewBtn').onclick = async () => {
  const name = current(), button = $('reviewBtn');
  button.disabled = true;
  $('status').textContent = 'Reviewing... this can take a minute.';
  const r = await post('/api/build/review', reviewBody());
  button.disabled = false;
  $('status').textContent = r.error || '';
  if (r.review && name === current()) { design.review = r.review; renderReview(); save(0); }
};

$('copyBtn').onclick = async () => {
  const r = await post('/api/build/prompt', reviewBody());
  if (r.prompt) await navigator.clipboard.writeText(r.prompt);
  $('status').textContent = r.error || 'Prompt copied. Paste it into a chat assistant.';
};

$('addTable').onclick = addTable;
$('exercise').onchange = load;
$('notes').oninput = () => { design.notes = $('notes').value; save(); };

const keyState = has => $('keyState').textContent = has ? 'Credentials found.' : 'No credentials yet.';
const saveKey = async key => { const r = await post('/api/build/key', {key}); $('key').value = ''; r.error ? $('status').textContent = r.error : keyState(r.has_key); };
$('saveKey').onclick = () => $('key').value.trim() && saveKey($('key').value);
$('removeKey').onclick = () => saveKey('');

document.addEventListener('click', e => {
  if (e.target.dataset.tab) showTab(e.target.dataset.tab);
  if (e.target.dataset.design) { $('exercise').value = e.target.dataset.design; load(); showTab('designer'); }
});
document.addEventListener('change', async e => {
  const id = e.target.dataset.check;
  if (!id) return;
  await post('/api/build/check', {id, done: e.target.checked});
  Object.values(DATA).flat().forEach(item => { if (item && item.id === id) item.done = e.target.checked; });
  renderLists();
});

(async () => {
  DATA = await get('/api/build');
  $('exercise').innerHTML = DATA.exercises.map(e => option(e.id, '', e.title)).join('') + option('free', '', 'Free design');
  keyState(DATA.has_key);
  renderLists();
  await load();
  const tab = location.hash.slice(1);
  if (['lakehouse', 'prompts', 'exercises', 'designer'].includes(tab)) showTab(tab);
})();
