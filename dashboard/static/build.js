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

let DATA, design = {tables: [], notes: '', review: null}, saveTimer;

/* ---------- checklists ---------- */
const check = item => `<label class="done-box"><input type="checkbox" data-check="${item.id}" ${item.done ? 'checked' : ''}> Done</label>`;

function renderLists() {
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
  if (name === 'designer') ERD.fit();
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
  const exercise = DATA.exercises.find(e => e.id === current());
  $('question').innerHTML = exercise ? md(exercise.question) : current() === 'capstone'
    ? '<p><b>Your capstone model.</b> Draw the fact and dimension tables for your project, and say what one row is in each.</p>'
    : '<p>Free design: describe what you are modeling in the notes.</p>';
  $('notes').value = design.notes || '';
  $('sqlBox').hidden = true;
  ERD.set(design); renderReview();
}

const option = (value, chosen, text = value) => `<option value="${esc(value)}" ${value === chosen ? 'selected' : ''}>${esc(text)}</option>`;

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

ERD.init($('erd'), () => { save(); if (!$('sqlBox').hidden) $('sqlText').textContent = ERD.sql(); });
$('erd').addEventListener('erd-select', e => { $('linkBar').hidden = !e.detail; $('linkText').textContent = e.detail; });
$('unlink').onclick = () => ERD.unlink();
$('addTable').onclick = () => ERD.addTable();
$('tidy').onclick = () => ERD.tidy();
$('fit').onclick = () => ERD.fit();
$('zoomIn').onclick = () => ERD.zoom(1.2);
$('zoomOut').onclick = () => ERD.zoom(1 / 1.2);
$('fromSqlBtn').onclick = () => { $('fromSqlBox').hidden = !$('fromSqlBox').hidden; if (!$('fromSqlBox').hidden) $('fromSqlText').focus(); };
$('fromSqlAdd').onclick = () => {
  const r = ERD.fromSQL($('fromSqlText').value, confirm);
  const skipped = r.skipped.length ? ` Skipped ${r.skipped.join(', ')}: no column list.` : '';
  $('fromSqlMsg').textContent = r.cancelled ? 'Nothing changed.' : r.count ? `Added ${r.count} table${r.count > 1 ? 's' : ''}.${skipped}` : `No CREATE TABLE statement with columns found.${skipped}`;
};
$('sqlBtn').onclick = () => { $('sqlBox').hidden = !$('sqlBox').hidden; $('sqlText').textContent = ERD.sql() || '-- no tables yet'; };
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

async function fromHash() {          // "#designer:model-01_..." opens the designer on that exercise
  const [tab, exercise] = location.hash.slice(1).split(':');
  if (exercise && (exercise === 'capstone' || DATA.exercises.some(e => e.id === exercise))) { $('exercise').value = exercise; await load(); }
  if (['prompts', 'exercises', 'designer'].includes(tab)) showTab(tab);
}
addEventListener('hashchange', fromHash);

(async () => {
  DATA = await get('/api/build');
  $('exercise').innerHTML = DATA.exercises.map(e => option(e.id, '', e.title)).join('') + option('capstone', '', 'My capstone') + option('free', '', 'Free design');
  keyState(DATA.has_key);
  renderLists();
  await load();
  await fromHash();
})();
