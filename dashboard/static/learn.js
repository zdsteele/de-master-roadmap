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
    <a class="now" href="/learn/delta"><small>Delta Lake · lesson ${t.number} of ${t.total}</small><b>${esc(t.title)}</b>
      <span>${t.ticked} of ${t.tasks} tasks done</span><i>${t.ticked ? 'Keep going →' : 'Start →'}</i></a>
    <h2>Or pick something else</h2>
    ${row('/code', 'Code problems', d.new_goal ? `${d.new_today} of ${d.new_goal} new problems solved today` : "No new problems due today. Reviews and extra practice")}
    ${row('/learn/sql', 'SQL', `Question ${d.tracks.sql.number} of ${d.tracks.sql.total}: ${d.tracks.sql.title}`)}
    ${row('/learn/model', 'Data modeling', `Lesson ${d.tracks.model.number} of ${d.tracks.model.total}: ${d.tracks.model.title}`)}
    ${row('/learn/tuning', 'Spark tuning', `Problem ${d.tracks.tuning.number} of ${d.tracks.tuning.total}: ${d.tracks.tuning.title}`)}
    ${row('/learn/spark', 'Spark deep dive', `Lesson ${s.number} of ${s.total}: ${s.title}`)}
    ${d.prompts ? row('/build#prompts', 'Pipeline design', d.prompts) : ''}
    <h2>What is what</h2>
    <table><tbody>
      <tr><td><b>Delta Lake</b></td><td>How tables are stored and pipelines are built. Read the book, run it, explain it.</td></tr>
      <tr><td><b>Spark deep dive</b></td><td>Why jobs are slow or fast. What Databricks hides from you.</td></tr>
      <tr><td><b>SQL</b></td><td>Asking questions of tables. One question per step, checked for you.</td></tr>
      <tr><td><b>Spark tuning</b></td><td>Run a slow job, change one thing, compare.</td></tr>
      <tr><td><b>Data modeling</b></td><td>Deciding which tables should exist, before writing any code.</td></tr>
      <tr><td><b>Pipeline design</b></td><td>Interview-style questions: how would you build this system?</td></tr>
      <tr><td><b>Code problems</b></td><td>Daily DSA, SQL and PySpark practice.</td></tr>
      <tr><td><b><a href="/capstone">Capstone project</a></b></td><td>Your portfolio project, using all of the above.</td></tr>
    </tbody></table>`;
}

const problemsSeen = {}, picks = {};        // SQL question data from the server; quiz choices
const grid = t => `<div class="sqltable"><b>${esc(t.name)}</b><table><thead><tr>${t.columns.map(c => `<th>${esc(c.name)}</th>`).join('')}</tr></thead>
  <tbody>${t.rows.map(r => `<tr>${r.map(v => `<td>${v === null ? '<i>empty</i>' : esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const hint = t => t.hint ? `<details><summary>Stuck? Show a hint</summary><p>${esc(t.hint)}</p></details>` : '';

function sqlBody(task) {
  const p = problemsSeen[task.key];
  if (!p) { get('/api/problem?key=' + encodeURIComponent(task.key)).then(r => { problemsSeen[task.key] = r; draw(); }); return '<p class="sub">Loading tables…</p>'; }
  const out = output[task.id];
  return `<p>Your result needs these columns, in this order: <code>${esc(task.columns)}</code></p>
    <div class="sqltables">${(p.tables || []).filter(t => task.tables.includes(t.name)).map(grid).join('')}</div>
    <textarea rows="8" class="code" spellcheck="false" data-answer="${task.id}" placeholder="SELECT ...">${esc(task.mine || p.source)}</textarea>
    <button data-sql="${task.id}">▶ Run and check</button>
    ${out ? `<p class="verdict ${out.status === 'PASS' ? 's-PASS' : 's-FAIL'}">${out.status === 'PASS' ? '✓ Correct. Saved.' : '✗ Not yet. Compare your result with the expected one below.'}</p><pre class="out">${esc(out.text)}</pre>` : ''}
    ${hint(task)}<details><summary>Give up? Show one working answer</summary><pre class="out">${esc(task.solution)}</pre></details>`;
}

const running = {};       // tuning task id -> the version being run
function uiBox(links, look) {
  if (!links.length) return look ? `<div class="lookbox"><b>👀 After you run, you will look at the Spark UI here.</b><p>${esc(look)}</p></div>` : '';
  return `<div class="lookbox"><b>👀 Now look at the Spark UI</b><ol><li>Click: ${links.map(l => `<a class="btn" target="_blank" href="${esc(l[1] + (l[2] || 'stages/'))}">Open ${esc(l[0])}</a>`).join(' ')}</li>
    <li>${esc(look || 'Look at how many tasks ran and how long each one took.')}</li></ol><p class="sub">This is the saved Spark UI (port 18080). It stays after the run ends. If it says "not found", wait a few seconds and reload.</p></div>`;
}
function tuneBody(task) {
  const busy = running[task.id], rows = task.options.filter(o => task.results[o.id]);
  const num = n => n.toLocaleString();
  return `<div class="ops">${task.options.map(o => `<button data-tune="${task.id}" data-option="${esc(o.id)}" ${busy ? 'disabled' : ''}>${busy === o.id ? 'Running… about a minute' : '▶ ' + esc(o.label)}</button>`).join('')}</div>
    <table class="compare"><thead><tr><th>Version</th><th>The one change</th></tr></thead><tbody>${task.options.map(o => `<tr><td>${esc(o.label)}</td><td><code>${esc(o.change)}</code></td></tr>`).join('')}</tbody></table>
    ${output[task.id] ? `<pre class="out">${esc(output[task.id])}</pre>` : ''}
    ${rows.length ? `<div class="scroll"><table class="compare"><thead><tr><th>Version</th><th>Time</th><th>Tasks</th><th>Typical task</th><th>Busiest task</th><th>Moved between workers</th><th>Spilled to disk</th></tr></thead><tbody>
      ${rows.map(o => { const r = task.results[o.id]; return `<tr><td><b>${esc(o.label)}</b></td><td><b>${r.seconds} s</b></td><td>${num(r.tasks)}</td><td>${num(r.typical_rows)} rows<br>${num(r.typical_ms)} ms</td><td>${num(r.busiest_rows)} rows<br>${num(r.slowest_ms)} ms</td><td>${r.shuffle_mb} MB</td><td>${r.spill_mb} MB</td></tr>`; }).join('')}</tbody></table></div>
      <p class="sub">Typical and busiest are for the stage that did the joining or grouping (a stage is one round of tasks). Times vary a little between runs.</p>` : ''}
    ${uiBox(task.options.filter(o => task.ui[o.id]).map(o => [o.label, task.ui[o.id], task.tab]), task.look)}`;
}

const DATA = '05_lakehouse/spark_cluster/data/';
const whereBox = (text, folder) => `<p class="where">📁 ${esc(text)}${folder ? ` <code>${esc(folder)}</code>` : ''}</p>`;
function where(task) {              // where this task's files live, so you look in the right folder
  if (task.type === 'file') return whereBox('This file is in', DATA + task.path.slice(0, task.path.lastIndexOf('/') + 1));
  if (task.type === 'tune') return task.case === 'files' ? whereBox('The files this makes are in', DATA + 'tuning/') : whereBox('The rows are made in memory. No table files to look for.');
  if (task.type === 'sql') return whereBox('The tables live in the Postgres container. A correct query is saved in', `profiles/${document.querySelector('.side span b').textContent}/02_sql/sql_problems.sql`);
  if (task.type !== 'run') return '';
  const exercise = task.script.match(/^ex\d\d/)?.[0];
  if (exercise === 'ex06') return whereBox('This exercise works in memory. It makes no files.');
  if (exercise) return whereBox('This exercise writes its files in', `${DATA}${exercise}/`) ;
  return /^lab(04|09|10)/.test(task.script) ? whereBox('This lab writes temporary files inside the Spark container (/tmp), not in your project folder.') : '';
}

function body(task) {
  if (task.type === 'tune') return tuneBody(task);
  if (task.type === 'sql') return sqlBody(task);
  if (task.type === 'design') return `<a class="btn" href="/build#designer:${task.exercise}">Open the designer</a>`;
  if (task.type === 'compare') return `<details><summary>Show the model answer</summary><p><b>In plain words:</b> ${md(task.plain)}</p><div class="md">${md(task.body)}</div></details>`;
  if (task.type === 'quiz') {
    const mine = picks[task.id];
    return `<div class="quiz">${task.choices.map((c, i) => `<button class="ghost ${mine === i ? (i === task.right ? 'right' : 'wrong') : ''}" data-choice="${i}" data-q="${task.id}">${esc(c)}</button>`).join('')}
      ${mine === undefined ? '' : mine === task.right ? `<p><b class="s-PASS">Right.</b> ${esc(task.why)}</p>` : '<p><b class="s-FAIL">Not that one.</b> Try again.</p>'}</div>`;
  }
  const out = output[task.id];
  const shown = out ? `<pre class="out">${esc(out)}</pre>` : '';
  if (task.type === 'read') return `<a class="btn" target="_blank" href="${task.url || '/book'}#page=${task.page}">Open the book at this page</a>`;
  if (task.type === 'walk') return `<a class="btn" href="/walk">Open the step-by-step page</a>`;
  if (task.type === 'lesson') return `<div class="md lessonbody">${md(task.body).replaceAll('<a href="/book', '<a target="_blank" href="/book')}</div>`;
  if (task.type === 'run') return `<button data-run="${task.id}">▶ Run</button> <span class="sub">${esc(task.script)}</span>${shown}${task.seen ? `<details><summary>What you should see (open after you run it)</summary><div class="md">${md(task.seen)}</div></details>` : ''}${uiBox(task.ui ? [['this run', task.ui, task.tab]] : [], task.look)}`;
  if (task.type === 'file') return `<button class="ghost" data-file="${task.id}">Show the file</button>${shown}`;
  if (task.type === 'answer') return (task.questions ? `<div class="md">${md(task.questions)}</div>` : '') + `<textarea rows="4" data-answer="${task.id}" placeholder="Type your answer. It saves by itself.">${esc(task.mine)}</textarea>`
    + hint(task) + (task.answer ? `<details><summary>Show a model answer (after you wrote yours)</summary><div class="md">${md(task.answer)}</div></details>` : '');
  return '';
}

const LABEL = {tune: 'Experiment', sql: 'Write the query', quiz: 'Check', compare: 'Compare', design: 'Draw', walk: 'Watch', read: 'Read', lesson: 'Explained', run: 'Run', file: 'Look', answer: 'Answer', do: 'Do'};

function draw() {
  const step = steps[at], reading = step.tasks.filter(t => t.type === 'read');
  const tasks = [...reading, ...step.tasks.filter(t => t.type !== 'read')];          // a book chapter is always the first thing to do
  const here = tasks.findIndex(t => !t.done);
  const card = (t, i) => `<section class="task ${t.done ? 'did' : ''} ${i === here ? 'here' : ''}" id="t${i}">
        <div class="n">${t.done ? '✓' : i + 1}</div>
        <div class="what">${i === here ? '<em>You are here</em>' : ''}<p><b>${LABEL[t.type]}.</b> ${esc(t.text)}</p>${where(t)}${body(t)}
          <div class="finish"><button class="${t.done ? 'ghost' : ''}" data-tick="${t.id}">${t.done ? 'Undo' : 'Done ✓'}</button></div></div>
      </section>`;
  const count = step.tasks.filter(t => t.done).length;
  main.innerHTML = `<div class="stepbar"><button class="ghost" data-go="${at - 1}" ${at ? '' : 'disabled'}>← Back</button>
      <select id="pick">${steps.map((s, i) => `<option value="${i}" ${i === at ? 'selected' : ''}>${s.done ? '✓ ' : ''}Lesson ${i + 1}: ${esc(s.title)}</option>`).join('')}</select>
      <button class="ghost" data-go="${at + 1}" ${at < steps.length - 1 ? '' : 'disabled'}>Next →</button></div>
    <h1>Lesson ${at + 1} of ${steps.length}: ${esc(step.title)}</h1><p class="sub">${esc(step.why)}</p>
    ${step.goal ? `<div class="goal"><b>🎯 What this lesson teaches</b><p>${esc(step.goal.teaches)}</p><b>You are done when you can:</b><ul>${step.goal.can.map(c => `<li>${esc(c)}</li>`).join('')}</ul></div>` : ''}
    <div class="track big"><div class="fill" style="width:${100 * count / step.tasks.length}%"></div></div>
    <p class="sub">This lesson has ${step.tasks.length} tasks, numbered below. ${count} done. Do them top to bottom.</p>`
    + reading.map(card).join('')
    + `
    ${step.pictures?.length ? '<p class="sub">The pictures show what happens. You do not need to open any Python file to follow this lesson.</p><div id="pics"></div>' : ''}
    ${step.shots?.length ? '<p class="sub">This is what the Spark UI shows for this lesson, from a real run on this computer. To look around yourself, press Run in the tasks below, then Open Spark UI.</p><div id="shots"></div>' : ''}`
    + tasks.slice(reading.length).map((t, i) => card(t, reading.length + i)).join('')
    + (track !== 'sql' && step.tasks.some(t => t.done || t.mine) ? `<p style="margin-top:24px"><button class="ghost" data-restart="${step.id}">↺ Start this lesson over</button></p>` : '')
    + (step.done && at < steps.length - 1 ? `<button class="big" data-go="${at + 1}">Lesson ${at + 1} finished. Go to lesson ${at + 2} →</button>` : '');
  if (step.pictures?.length) Pictures.mount(document.getElementById('pics'), step.id, step.pictures);
  if (step.shots?.length) SparkShots.mount(document.getElementById('shots'), step.id, step.shots);
}

const find = id => steps.flatMap(s => s.tasks).find(t => t.id === id);

main.addEventListener('click', async e => {
  const d = e.target.dataset;
  if (d.go !== undefined) { at = +d.go; draw(); scrollTo(0, 0); }
  if (d.restart && confirm('Untick every task in this lesson and clear the answers you typed for it?')) {
    Object.values(timers).forEach(clearTimeout);
    const r = await post('/api/learn/reset', {step: d.restart});
    if (r.error) return alert(r.error);
    steps[at].tasks.forEach(t => { t.done = false; t.mine = ''; if (t.results) t.results = {}; delete output[t.id]; delete picks[t.id]; }); steps[at].done = false; draw(); scrollTo(0, 0);
  }
  if (d.tune) {
    const task = find(d.tune);
    running[task.id] = d.option; output[task.id] = ''; draw();
    const r = await post('/api/learn/tune', {id: task.id, option: d.option});
    delete running[task.id];
    if (r.results) task.results = r.results;
    if (r.ui && r.ui.length) task.ui[d.option] = r.ui[r.ui.length - 1];
    output[task.id] = r.error || (r.ok ? '' : 'IT FAILED. Copy this and ask Claude.\n\n' + r.output);
    draw();
  }
  if (d.choice !== undefined) { picks[d.q] = +d.choice; draw(); }
  if (d.sql) {
    const task = find(d.sql), p = problemsSeen[task.key], source = main.querySelector(`[data-answer="${d.sql}"]`).value;
    e.target.disabled = true; e.target.textContent = 'Checking…';
    const r = await post('/api/run', {key: task.key, source});
    output[task.id] = {status: r.status, text: r.error || r.output};
    if (r.status === 'PASS') {
      const saved = await post('/api/save', {key: task.key, source, base: p.source});
      if (saved.source !== undefined) p.source = saved.source;
      if (!task.done) { await post('/api/learn/save', {id: task.id, done: true}); task.done = true; }
    }
    draw();
  }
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
    if (r.ui && r.ui.length) find(d.run).ui = r.ui[r.ui.length - 1];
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
let schema = [], logFiles = [], code = {steps: []};
const MARK = {new: '← NEW in this step', removed: '← removed from the table by this step (still on disk)', dead: '(old, not in the table)', live: ''};
function folder(h) {
  const line = (indent, name, cls, note) => `<div class="${cls}">${indent}${esc(name)}${note ? `   <b>${note}</b>` : ''}</div>`;
  const added = new Set(h.commits.map(c => c.version));
  const logs = logFiles.filter(n => !/^\d/.test(n) || parseInt(n, 10) <= h.version);
  return `<h2>The folder on your computer</h2><p class="sub">05_lakehouse/spark_cluster/data/walk/ &nbsp;·&nbsp; .json = what changed, .crc = a checksum you can ignore</p><div class="tree">`
    + line('', 'customers/', '', '')
    + line('    ', '_delta_log/', '', '← the diary')
    + logs.map(n => line('        ', n, added.has(parseInt(n, 10)) ? 'new' : '', added.has(parseInt(n, 10)) ? MARK.new : '')).join('')
    + h.files.filter(f => f.state !== 'gone').sort((a, b) => a.rows[0][0] - b.rows[0][0]).map(f => line('    ', f.name, f.state, MARK[f.state])).join('')
    + '</div>';
}
const KIND = {long: 'whole number', string: 'text'};
const schemaCard = () => schema.length ? `<h2>The table: customers</h2><table><thead><tr><th>Column</th><th>Type</th><th>Can be empty?</th></tr></thead><tbody>
  ${schema.map(f => `<tr><td><b>${esc(f.name)}</b></td><td>${esc(f.type)}${KIND[f.type] ? ` (${KIND[f.type]})` : ''}</td><td>${f.nullable ? 'yes' : 'no'}</td></tr>`).join('')}</tbody></table>
  <p class="sub">Delta saved this in the log when the table was created, in the metaData entry of version 0.</p>` : '';
const short = name => 'file ' + name.split('-')[2];
const BADGE = {new: 'NEW', live: 'in the table', removed: 'JUST REMOVED', dead: 'old, not in the table', gone: 'DELETED FROM DISK'};
let history_ = [], shownAt = 0, busy = false, problem = '';

const card = f => `<div class="file ${f.state}"><b>${short(f.name)}</b><em>${BADGE[f.state]}</em>
  <table><tbody>${f.rows.map(r => `<tr><td>${r[0]}</td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('')}</tbody></table></div>`;

function drawWalk() {
  const done = history_.length, h = history_[shownAt - 1], next = OPS[done];
  const group = (title, states) => { const fs = h.files.filter(f => states.includes(f.state)).sort((a, b) => a.rows[0][0] - b.rows[0][0]); return fs.length ? `<h2>${title} (${fs.length})</h2><div class="files">${fs.map(card).join('')}</div>` : ''; };
  const where = `${whereBox('Your practice table is in', DATA + 'walk/customers/')}
    <p class="sub">Look in <b>walk</b>. The <b>ex01</b> folder next to it belongs to the big exercise in the Delta Lake lessons, and Reset here does not touch it.</p>`;
  // the picture of the table comes first, so it is on screen without scrolling; the code and the other details follow it
  main.innerHTML = `<h1>Watch a table change</h1><p class="sub"><b>Green</b> = done, <b>red</b> = not run yet, <b>blue</b> = the one you are looking at.</p>
    <div class="ops">${OPS.map((o, i) => `<button class="${i === shownAt - 1 ? 'here' : i < done ? 'did' : 'todo'}" data-show="${i + 1}" >${i < done ? '✓ ' : ''}${i + 1}. ${o[0]}</button>`).join('')}</div>
    ${next ? `<button class="big" data-step="${done + 1}" ${busy ? 'disabled' : ''}>${busy ? 'Running… leave this page open' : `▶ Do step ${done + 1}: ${next[0]}`}</button>`
           : '<a class="btn" href="/learn/delta">All done. Back to the lesson</a>'}
    ${done ? `<button class="ghost" data-reset="walk" ${busy ? 'disabled' : ''}>↺ Reset</button>` : ''}
    ${problem ? `<pre class="out">${esc(problem)}</pre>` : ''}
    ${h ? `<h1 class="step-title">Step ${shownAt}: ${OPS[shownAt - 1][0]}</h1><p>${esc(OPS[shownAt - 1][2])}</p>
      ${h.answer ? `<p><b>${esc(h.answer)}</b></p>` : ''}
      ${folder(h)}
      ${group('The table right now', ['new', 'live'])}${group('Just removed by this step', ['removed'])}${group('Deleted from disk', ['gone'])}${group('Older files still on disk', ['dead'])}
      <h2>What got written in the log</h2>${h.commits.length ? h.commits.map(c => `<div class="commit"><b>Version ${c.version}: ${esc(c.operation)}</b>
          ${c.added.map(n => `<div class="s-PASS">+ add ${short(n)}</div>`).join('')}${c.removed.map(n => `<div class="s-FAIL">− remove ${short(n)}</div>`).join('')}</div>`).join('') : '<p class="sub">Nothing. Reading never writes to the log.</p>'}
      ${quiz(shownAt)}
      <h2>The PySpark code that ran</h2><pre class="out">${esc(code.steps[shownAt - 1] || OPS[shownAt - 1][1])}</pre>
      <p class="sub">T is the table's folder: "/data/walk/customers"</p>
      <div class="lookbox"><b>👀 One Spark UI for all the steps</b><ol><li><a class="btn" target="sparkwalk" href="http://localhost:4050/SQL/">Open the Spark UI</a> once, and leave that tab open.</li>
        <li>After each step, press <b>F5</b> in that tab. A new query named <b>STEP ${shownAt}</b> appears. Click it. Skip the ones marked IGNORE.</li></ol>
        <p class="sub">Only steps run since this Spark session started are listed. Reset starts a fresh, empty one.</p></div>
      ${schemaCard()}${where}` : preview(shownAt, done) + where}
    `;
}
// a step that has not been run yet: what it will do, before there is anything to show
function preview(n, done) {
  return `<h1 class="step-title">Step ${n}: ${OPS[n - 1][0]}</h1><p><b>Not run yet.</b> ${n === done + 1 ? 'Press the blue button above to run it.' : `Steps run in order. <button class="ghost" data-show="${done + 1}">Go to step ${done + 1}, the next one</button>`}</p>
    <h2>The PySpark code it will run</h2><pre class="out">${esc(code.steps[n - 1] || OPS[n - 1][1])}</pre><p class="sub">T is the table's folder: "/data/walk/customers"</p>`;
}

main.addEventListener('click', async e => {
  const d = e.target.dataset;
  if (main.dataset.view !== 'walk') return;
  if (d.show) { shownAt = +d.show; drawWalk(); main.querySelector('.step-title').scrollIntoView({behavior: 'smooth'}); }
  if (d.reset && confirm('Delete the practice table and start again from step 1?')) {
    const r = await post('/api/learn/walk/reset', {});
    if (r.history) { history_ = r.history; schema = r.schema; logFiles = r.log_files; }
    problem = r.error || ''; shownAt = history_.length || 1; Object.keys(picked).forEach(k => delete picked[k]); drawWalk();
  }
  if (d.pick !== undefined) { picked[shownAt] = +d.pick; drawWalk(); }
  if (d.step && !busy) {
    if (+d.step === 1) Object.keys(picked).forEach(k => delete picked[k]);
    e.preventDefault(); busy = true; problem = ''; drawWalk();
    const r = await post('/api/learn/walk', {step: +d.step});
    busy = false;
    if (r.error && r.error.startsWith('The dashboard restarted')) { alert('The app restarted, so this page was out of date. It will reload now. Then press the blue button again.'); return location.reload(); }
    if (r.history) { history_ = r.history; schema = r.schema; logFiles = r.log_files; }
    problem = r.error || (r.ok ? '' : 'IT FAILED. Copy this and ask Claude.\n\n' + r.output);
    shownAt = history_.length || 1; drawWalk();
  }
});

(async () => {
  if (main.dataset.view === 'start') return start();
  if (main.dataset.view === 'walk') { const w = await get('/api/learn/walk'); history_ = w.history; schema = w.schema; logFiles = w.log_files; code = w.code; shownAt = history_.length || 1; return drawWalk(); }
  steps = (await get('/api/learn/' + track)).steps;
  at = Math.max(0, steps.findIndex(s => !s.done));
  draw();
})();
