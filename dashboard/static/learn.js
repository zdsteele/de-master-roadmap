const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const md = text => window.marked ? marked.parse(text) : `<pre>${esc(text)}</pre>`;
const TOKEN = document.querySelector('meta[name=dash-token]').content;
const get = async url => (await fetch(url)).json();
const post = async (url, body) => {
  const r = await fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Dash-Token': TOKEN}, body: JSON.stringify(body)});
  return r.status === 403 ? {error: 'The dashboard restarted. Reload this page.'} : r.json();
};
const main = $('main'), track = main.dataset.track;
let steps = [], at = 0;
const output = {};        // run results and opened files, kept while you move between steps

async function start() {
  const d = await get('/api/start'), t = d.tracks.delta, s = d.tracks.spark;
  const row = (href, title, text) => `<a class="pick" href="${href}"><b>${title}</b><span>${esc(text)}</span></a>`;
  main.innerHTML = `<h1>Do this now</h1>
    <a class="now" href="/learn/delta"><small>Delta Lake · step ${t.number} of ${t.total}</small><b>${esc(t.title)}</b>
      <span>${t.ticked} of ${t.tasks} tasks done</span><i>${t.ticked ? 'Keep going →' : 'Start →'}</i></a>
    <h2>Or pick something else</h2>
    ${row('/code', 'Code problems', d.new_goal ? `${d.new_today} of ${d.new_goal} new problems solved today` : "No new problems due today. Reviews and extra practice")}
    ${row('/learn/spark', 'Spark deep dive', `Lesson ${s.number} of ${s.total}: ${s.title}`)}
    ${d.exercises ? row('/build#exercises', 'Data modeling', d.exercises) : ''}
    ${d.prompts ? row('/build#prompts', 'Pipeline design', d.prompts) : ''}
    <h2>What is what</h2>
    <table><tbody>
      <tr><td><b>Delta Lake</b></td><td>How tables are stored and pipelines are built. Read the book, run it, explain it.</td></tr>
      <tr><td><b>Spark deep dive</b></td><td>Why jobs are slow or fast. What Databricks hides from you.</td></tr>
      <tr><td><b>Data modeling</b></td><td>Deciding which tables should exist, before writing any code.</td></tr>
      <tr><td><b>Pipeline design</b></td><td>Interview-style questions: how would you build this system?</td></tr>
      <tr><td><b>Code problems</b></td><td>Daily DSA, SQL and PySpark practice.</td></tr>
    </tbody></table>`;
}

function body(task) {
  const out = output[task.id];
  const shown = out ? `<pre class="out">${esc(out)}</pre>` : '';
  if (task.type === 'read') return `<a class="btn" target="_blank" href="/book#page=${task.page}">Open the book at this page</a>`;
  if (task.type === 'walk') return `<a class="btn" href="/walk">Open the step-by-step page</a>`;
  if (task.type === 'lesson') return `<div class="md lessonbody">${md(task.body)}</div>`;
  if (task.type === 'run') return `<button data-run="${task.id}">▶ Run</button> <span class="sub">${esc(task.script)}</span>${shown}`;
  if (task.type === 'file') return `<button class="ghost" data-file="${task.id}">Show the file</button>${shown}`;
  if (task.type === 'answer') return `<textarea rows="4" data-answer="${task.id}" placeholder="Type your answer. It saves by itself.">${esc(task.mine)}</textarea>`
    + (task.answer ? `<details><summary>Show a model answer (after you wrote yours)</summary><p>${esc(task.answer)}</p></details>` : '');
  return '';
}

const LABEL = {walk: 'Watch', read: 'Read', lesson: 'Read', run: 'Run', file: 'Look', answer: 'Answer', do: 'Do'};

function draw() {
  const step = steps[at], here = step.tasks.findIndex(t => !t.done);
  const count = step.tasks.filter(t => t.done).length;
  main.innerHTML = `<div class="stepbar"><button class="ghost" data-go="${at - 1}" ${at ? '' : 'disabled'}>← Back</button>
      <select id="pick">${steps.map((s, i) => `<option value="${i}" ${i === at ? 'selected' : ''}>${s.done ? '✓ ' : ''}Step ${i + 1}: ${esc(s.title)}</option>`).join('')}</select>
      <button class="ghost" data-go="${at + 1}" ${at < steps.length - 1 ? '' : 'disabled'}>Next →</button></div>
    <h1>Step ${at + 1} of ${steps.length}: ${esc(step.title)}</h1><p class="sub">${esc(step.why)}</p>
    <div class="track big"><div class="fill" style="width:${100 * count / step.tasks.length}%"></div></div>
    <p class="sub">${count} of ${step.tasks.length} done. Do them top to bottom.</p>`
    + step.tasks.map((t, i) => `<section class="task ${t.done ? 'did' : ''} ${i === here ? 'here' : ''}" id="t${i}">
        <div class="n">${t.done ? '✓' : i + 1}</div>
        <div class="what">${i === here ? '<em>You are here</em>' : ''}<p><b>${LABEL[t.type]}.</b> ${esc(t.text)}</p>${body(t)}
          <div class="finish"><button class="${t.done ? 'ghost' : ''}" data-tick="${t.id}">${t.done ? 'Undo' : 'Done ✓'}</button></div></div>
      </section>`).join('')
    + (step.done && at < steps.length - 1 ? `<button class="big" data-go="${at + 1}">Step ${at + 1} finished. Go to step ${at + 2} →</button>` : '');
}

const find = id => steps.flatMap(s => s.tasks).find(t => t.id === id);

main.addEventListener('click', async e => {
  const d = e.target.dataset;
  if (d.go !== undefined) { at = +d.go; draw(); scrollTo(0, 0); }
  if (d.tick) {
    const task = find(d.tick), r = await post('/api/learn/save', {id: task.id, done: !task.done});
    if (r.error) return alert(r.error);
    task.done = !task.done; steps[at].done = steps[at].tasks.every(t => t.done); draw();
    if (task.done) document.querySelector('.task.here')?.scrollIntoView({behavior: 'smooth', block: 'center'});
  }
  if (d.file) {
    const r = await get('/api/learn/file?id=' + encodeURIComponent(d.file));
    output[d.file] = r.error || r.text; draw();
  }
  if (d.run) {
    e.target.disabled = true; e.target.textContent = 'Running… (1 to 3 minutes, leave this page open)';
    const r = await post('/api/learn/run', {id: d.run});
    output[d.run] = r.error || `${r.ok ? 'FINISHED OK' : 'IT FAILED. Copy this and ask Claude.'}\n\n${r.output}`;
    draw();
  }
});
main.addEventListener('change', e => { if (e.target.id === 'pick') { at = +e.target.value; draw(); } });
let timers = {};
main.addEventListener('input', e => {
  const id = e.target.dataset.answer;
  if (!id) return;
  const task = find(id); task.mine = e.target.value;
  clearTimeout(timers[id]);
  timers[id] = setTimeout(() => post('/api/learn/save', {id, answer: task.mine}), 500);
});

/* ---------- watch a table change ---------- */
const OPS = [
  ['Create the table', "write rows 0 to 9", 'Three new files and a brand new log. The table is those three files.'],
  ['Append more rows', "write rows 10 to 19, mode append", 'Only new files appear. Nothing old is touched.'],
  ['Update 5 rows', "UPDATE customers SET plan = 'pro' WHERE id < 5", 'The files holding ids 0 to 4 were not edited. New copies were written and the old ones marked removed. Look for a row that was copied without changing.'],
  ['Delete 2 rows', "DELETE FROM customers WHERE id >= 18", 'Same trick: the file holding 18 and 19 is rewritten without them.'],
  ['Merge (upsert)', "MERGE: change id 3, insert id 100", 'One row is updated (its file is rewritten) and one brand new row is added.'],
  ['Three tiny writes', "append one row, three times", 'Each write makes its own tiny file and its own log entry. This is how tables end up with thousands of small files.'],
  ['Compact them', "OPTIMIZE customers", 'Many small files become one. The rows are the same. The small files are only marked removed, still on disk.'],
  ['Time travel', "read the table with versionAsOf = 1", 'No file changes. Delta just reads the log up to version 1 and uses the files that were live then.'],
  ['Really delete old files', "VACUUM customers RETAIN 0 HOURS", 'Now the old files are gone from disk, and the history that needed them is gone too. Real tables keep 7 days by default. Never use 0 hours on real data.'],
];
// one check per step: [question, choices, index of the right one, why]
const QUIZ = [
  ['What is the table right now?', ['Every parquet file in the folder', 'The files the log says are added and not removed', 'The newest parquet file'], 1, 'The log decides. A folder can also hold dead files.'],
  ['What did the append do to the old files?', ['Nothing', 'Rewrote them', 'Removed them'], 0, 'An append only adds files.'],
  ['Why was row 5 copied into a new file?', ['It was updated to pro', 'It shared a file with rows 3 and 4, and files cannot be edited', 'Delta copies every row on an update'], 1, 'The whole file is rewritten, including rows that did not change.'],
  ['Where are rows 18 and 19 now?', ['Gone for good', 'Still on disk in a file the log marks removed', 'In the log'], 1, 'DELETE removed them from the table, not from the disk.'],
  ['What happens to id 100 in this merge?', ['It is inserted, because no row had that id', 'It updates an existing row', 'It is skipped'], 0, 'Matched rows are updated, unmatched rows are inserted.'],
  ['Why are many tiny files a problem?', ['They lose data', 'Every read has to open each one, which is slow', 'Delta cannot time travel over them'], 1, 'Opening files and reading their footers costs time however little is inside.'],
  ['Right after OPTIMIZE, are the small files deleted?', ['Yes', 'No, they are only marked removed'], 1, 'Only VACUUM deletes files.'],
  ['How did Delta show version 1?', ['It restored a backup', 'It read the log up to version 1 and used those files', 'It undid the update'], 1, 'Time travel is replaying the log to an earlier point.'],
  ['Why does version 1 fail now?', ['VACUUM deleted files that version needs', 'VACUUM deleted the whole log', 'Version numbers were reset'], 0, 'The log still describes version 1, but its files are gone.'],
];
const picked = {};      // step number -> the choice you clicked
function quiz(n) {
  const [question, choices, right, why] = QUIZ[n - 1], mine = picked[n];
  return `<div class="quiz"><h2>Check yourself</h2><p><b>${esc(question)}</b></p>`
    + choices.map((c, i) => `<button class="ghost ${mine === i ? (i === right ? 'right' : 'wrong') : ''}" data-pick="${i}">${esc(c)}</button>`).join('')
    + (mine === undefined ? '' : `<p>${mine === right ? '<b class="s-PASS">Right.</b> ' + esc(why) : '<b class="s-FAIL">Not that one.</b> Look at the cards and try again.'}</p>`) + '</div>';
}
const short = name => 'file ' + name.split('-')[2];
const BADGE = {new: 'NEW', live: 'in the table', removed: 'JUST REMOVED', dead: 'old, not in the table', gone: 'DELETED FROM DISK'};
let history_ = [], shownAt = 0, busy = false, problem = '';

const card = f => `<div class="file ${f.state}"><b>${short(f.name)}</b><em>${BADGE[f.state]}</em>
  <table><tbody>${f.rows.map(r => `<tr><td>${r[0]}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('')}</tbody></table></div>`;

function drawWalk() {
  const done = history_.length, h = history_[shownAt - 1], next = OPS[done];
  const group = (title, states) => { const fs = h.files.filter(f => states.includes(f.state)).sort((a, b) => a.rows[0][0] - b.rows[0][0]); return fs.length ? `<h2>${title} (${fs.length})</h2><div class="files">${fs.map(card).join('')}</div>` : ''; };
  main.innerHTML = `<h1>Watch a table change</h1><p class="sub">One button at a time. Each takes about half a minute.</p>
    <div class="ops">${OPS.map((o, i) => `<button class="${i === shownAt - 1 ? '' : 'ghost'}" data-show="${i + 1}" ${i < done ? '' : 'disabled'}>${i < done ? '✓ ' : ''}${i + 1}. ${o[0]}</button>`).join('')}</div>
    ${next ? `<button class="big" data-step="${done + 1}" ${busy ? 'disabled' : ''}>${busy ? 'Running… leave this page open' : `▶ Do step ${done + 1}: ${next[0]}`}</button>`
           : '<a class="btn" href="/learn/delta">All done. Back to the lesson</a>'}
    ${problem ? `<pre class="out">${esc(problem)}</pre>` : ''}
    ${h ? `<h1 style="margin-top:28px">Step ${shownAt}: ${OPS[shownAt - 1][0]}</h1><pre class="out">${esc(OPS[shownAt - 1][1])}</pre><p>${esc(OPS[shownAt - 1][2])}</p>
      ${h.answer ? `<p><b>${esc(h.answer)}</b></p>` : ''}
      <h2>What got written in the log</h2>${h.commits.length ? h.commits.map(c => `<div class="commit"><b>Version ${c.version}: ${esc(c.operation)}</b>
          ${c.added.map(n => `<div class="s-PASS">+ add ${short(n)}</div>`).join('')}${c.removed.map(n => `<div class="s-FAIL">− remove ${short(n)}</div>`).join('')}</div>`).join('') : '<p class="sub">Nothing. Reading never writes to the log.</p>'}
      ${group('The table right now', ['new', 'live'])}${group('Just removed by this step', ['removed'])}${group('Deleted from disk', ['gone'])}${group('Older files still on disk', ['dead'])}${quiz(shownAt)}` : ''}
    ${done ? '<p style="margin-top:28px"><a href="#" data-step="1">Start over from step 1</a></p>' : ''}`;
}

main.addEventListener('click', async e => {
  const d = e.target.dataset;
  if (main.dataset.view !== 'walk') return;
  if (d.show) { shownAt = +d.show; drawWalk(); }
  if (d.pick !== undefined) { picked[shownAt] = +d.pick; drawWalk(); }
  if (d.step && !busy) {
    if (+d.step === 1) Object.keys(picked).forEach(k => delete picked[k]);
    e.preventDefault(); busy = true; problem = ''; drawWalk();
    const r = await post('/api/learn/walk', {step: +d.step});
    busy = false;
    if (r.history) history_ = r.history;
    problem = r.error || (r.ok ? '' : 'IT FAILED. Copy this and ask Claude.\n\n' + r.output);
    shownAt = history_.length; drawWalk();
  }
});

(async () => {
  if (main.dataset.view === 'start') return start();
  if (main.dataset.view === 'walk') { history_ = (await get('/api/learn/walk')).history; shownAt = history_.length; return drawWalk(); }
  steps = (await get('/api/learn/' + track)).steps;
  at = Math.max(0, steps.findIndex(s => !s.done));
  draw();
})();
