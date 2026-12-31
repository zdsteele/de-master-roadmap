// The Capstone tab: pick a step, tick its tasks, edit its files (saved as you type) and run the Python ones on Spark.
(() => {
  const $ = id => document.getElementById(id);
  const TOKEN = document.querySelector('meta[name="dash-token"]').content;
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  let steps = [], where = {}, at = 0, file = null, editor = null, timer = null, pending = null, running = false;
  const outputs = {};                                      // file name -> what its last run printed

  const post = async (url, body) => {
    const r = await fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Dash-Token': TOKEN}, body: JSON.stringify(body)});
    return r.status === 403 ? {error: 'The dashboard restarted. Copy your work if it is not saved, then reload this page.'} : r.json();
  };
  const say = text => { $('status').textContent = text; };

  async function flush() {                                 // send the last edit now
    clearTimeout(timer);
    if (!pending) return;
    const {name, text} = pending; pending = null;
    const r = await post('/api/capstone/file', {name, text});
    say(r.ok ? 'Saved.' : r.error || 'Not saved.');
  }
  function edited(text) {
    file.text = text; pending = {name: file.name, text}; say('…');
    clearTimeout(timer); timer = setTimeout(flush, 700);
  }

  function showFile(f) {
    flush(); file = f;
    const py = f.name.endsWith('.py');
    $('files').innerHTML = steps[at].files.map((x, i) => `<button class="${x === f ? 'here' : 'ghost'}" data-file="${i}">${esc(x.name)}</button>`).join('');
    $('where').textContent = `Saved in ${where.mine}/${f.name}` + (f.run ? ` · tables go to ${where.data}/` : '');
    if (editor) { editor.setOption('mode', py ? 'python' : null); editor.setValue(f.text); editor.clearHistory(); }
    else $('editorHost').firstChild.value = f.text;
    $('run').style.display = $('runHint').style.display = f.run ? '' : 'none';
    showOutput(); say('');
  }
  function showOutput() {
    const r = outputs[file.name];
    $('out').style.display = r ? '' : 'none'; $('ui').style.display = r ? '' : 'none';
    if (r) $('out').textContent = r.error || r.output || '(nothing was printed)';
  }

  function drawSteps() {
    $('steps').innerHTML = steps.map((s, i) => `<button class="${i === at ? 'here' : s.tasks.every(t => t.done) ? 'did' : 'ghost'}" data-step="${i}">${s.tasks.every(t => t.done) ? '✓ ' : ''}${i + 1}. ${esc(s.title)}</button>`).join('');
  }
  function drawTasks() {
    $('tasks').innerHTML = steps[at].tasks.map((t, i) => `<div class="captask">
      <label><input type="checkbox" data-tick="${i}" ${t.done ? 'checked' : ''}> ${esc(t.text)}</label>
      ${t.type === 'read' ? ` <a target="_blank" href="/book#page=${t.page}">Open the book</a>` : ''}
      ${t.type === 'answer' ? `<textarea rows="2" data-answer="${i}" placeholder="${esc(t.hint || 'Your answer. It saves by itself.')}">${esc(t.mine)}</textarea>` : ''}</div>`).join('');
  }
  function show(i) {
    at = Math.max(0, Math.min(steps.length - 1, i));
    const s = steps[at];
    history.replaceState(null, '', '#' + (at + 1));
    drawSteps(); drawTasks();
    $('title').textContent = `Step ${at + 1}: ${s.title}`; $('why').textContent = s.why;
    $('links').innerHTML = (s.links || []).map(([label, url]) => `<a class="btn" target="_blank" href="${esc(url)}">${esc(label)}</a>`).join(' ');
    $('note').textContent = s.note || '';
    $('pics').innerHTML = '';
    if (s.pictures?.length) Pictures.mount($('pics'), s.id, s.pictures);
    showFile(s.files[0]);
  }

  async function run() {
    if (running || !file.run) return;
    const f = file;
    running = true; $('run').disabled = true; say('Running… the first run starts Spark and takes a minute.');
    clearTimeout(timer); pending = null;                   // the run saves the file itself
    let r;
    try { r = await post('/api/capstone/run', {name: f.name, text: f.text}); }
    catch (e) { r = {error: 'Could not reach the dashboard: ' + e}; }
    outputs[f.name] = r; running = false; $('run').disabled = false;
    if (file === f) { showOutput(); say(r.ok ? 'Done.' : 'It stopped with an error. Read the message below.'); }
  }

  document.addEventListener('click', e => {
    const d = e.target.dataset;
    if (d.step !== undefined && e.target.closest('#steps')) show(+d.step);
    if (d.file !== undefined) showFile(steps[at].files[+d.file]);
    if (e.target.id === 'run') run();
  });
  $('tasks').addEventListener('change', async e => {
    const i = e.target.dataset.tick;
    if (i === undefined) return;
    const t = steps[at].tasks[+i]; t.done = e.target.checked; drawSteps();
    const r = await post('/api/learn/save', {id: t.id, done: t.done});
    if (r.error) say(r.error);
  });
  const answerTimers = {};
  $('tasks').addEventListener('input', e => {
    const i = e.target.dataset.answer;
    if (i === undefined) return;
    const t = steps[at].tasks[+i]; t.mine = e.target.value;
    clearTimeout(answerTimers[t.id]); answerTimers[t.id] = setTimeout(async () => { const r = await post('/api/learn/save', {id: t.id, answer: t.mine}); if (r.error) say(r.error); }, 600);
  });

  (async () => {
    const r = await (await fetch('/api/capstone')).json();
    steps = r.steps; where = r;
    if (window.CodeMirror) {
      editor = CodeMirror($('editorHost'), {lineNumbers: true, indentUnit: 4, lineWrapping: true, viewportMargin: Infinity, extraKeys: {'Ctrl-Enter': run, 'Cmd-Enter': run, Tab: cm => cm.execCommand('insertSoftTab')}});
      editor.on('change', (cm, change) => { if (change.origin !== 'setValue') edited(cm.getValue()); });
    } else {
      const box = document.createElement('textarea'); box.rows = 24; box.className = 'code'; box.oninput = () => edited(box.value); $('editorHost').append(box);
    }
    show((+location.hash.slice(1) || steps.findIndex(s => !s.tasks.every(t => t.done)) + 1 || 1) - 1);
  })();
})();
