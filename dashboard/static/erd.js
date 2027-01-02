/* The model designer's canvas: tables you edit in place, and relationships you drag from one column to another.
   It edits the design object it is given: tables [{name, kind, grain, x, y, columns: [{name, type, key: '' | 'PK' | 'FK' | 'PK,FK', ref: 'table.column'}]}] */
const ERD = (() => {
  const KINDS = ['fact', 'dimension', 'bridge', 'other'];
  const TYPES = ['int', 'bigint', 'string', 'decimal(18,2)', 'double', 'date', 'timestamp', 'boolean'];
  const e = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  let host, world, svg, changed, design = {tables: []}, view = {x: 20, y: 20, z: 1}, selected = null;

  const isPK = c => c.key.includes('PK');
  const setKey = (c, pk) => { c.key = [pk ? 'PK' : '', c.ref ? 'FK' : ''].filter(Boolean).join(','); };
  const tableEl = i => world.querySelector(`[data-t="${i}"]`);
  const rowEl = (i, j) => tableEl(i).querySelector(`[data-c="${j}"]`);

  function init(element, onChange) {
    host = element; changed = onChange;
    host.innerHTML = `<div class="erd-world"><svg class="erd-lines"></svg></div><div class="erd-empty">No tables yet. Press <b>+ Table</b>, or double-click here.</div>
      <datalist id="erdTypes">${TYPES.map(t => `<option value="${t}">`).join('')}</datalist>`;
    world = host.querySelector('.erd-world'); svg = host.querySelector('svg');
    host.addEventListener('pointerdown', down);
    host.addEventListener('wheel', wheel, {passive: false});
    host.addEventListener('dblclick', ev => { if (ev.target === host || ev.target === world || ev.target === svg) addTable(point(ev)); });
    host.addEventListener('input', input);
    host.addEventListener('change', input);
    host.addEventListener('click', click);
    host.addEventListener('keydown', ev => {              // Enter in the last column's name or type starts the next column
      const row = ev.target.closest('[data-c]');
      if (ev.key !== 'Enter' || !row) return;
      const i = +ev.target.closest('[data-t]').dataset.t, j = +row.dataset.c;
      if (j === design.tables[i].columns.length - 1) addColumn(i);
    });
  }

  function set(d) { design = d; selected = null; render(); fit(); }

  function render() {
    world.querySelectorAll('.erd-table').forEach(n => n.remove());
    design.tables.forEach((t, i) => {
      const node = document.createElement('div');
      node.className = `erd-table ${KINDS.includes(t.kind) ? t.kind : 'other'}`;
      node.dataset.t = i;
      node.style.left = `${t.x}px`; node.style.top = `${t.y}px`;
      node.innerHTML = `<div class="erd-head" title="Drag to move">
          <input data-f="name" value="${e(t.name)}" placeholder="table name" spellcheck="false">
          <select data-f="kind">${KINDS.map(k => `<option ${k === t.kind ? 'selected' : ''}>${k}</option>`).join('')}</select>
          <button data-act="delTable" title="Delete table">✕</button></div>
        <input class="erd-grain" data-f="grain" value="${e(t.grain)}" placeholder="one row per ...">
        ${t.columns.map((c, j) => `<div class="erd-row" data-c="${j}">
            <i class="erd-dot left" title="Drag to another column to connect"></i>
            <button class="erd-key ${isPK(c) ? 'pk' : c.ref ? 'fk' : ''}" data-act="pk" title="Click to make this the primary key">${isPK(c) ? 'PK' : c.ref ? 'FK' : '·'}</button>
            <input data-f="name" value="${e(c.name)}" placeholder="column" spellcheck="false">
            <input data-f="type" value="${e(c.type)}" placeholder="type" list="erdTypes" spellcheck="false">
            <button class="erd-x" data-act="delColumn" title="Delete column">✕</button>
            <i class="erd-dot right" title="Drag to another column to connect"></i></div>`).join('')}
        <button class="erd-add" data-act="addColumn">+ column</button>`;
      world.appendChild(node);
    });
    host.querySelector('.erd-empty').style.display = design.tables.length ? 'none' : '';
    apply(); lines();
  }

  /* ---------- lines ---------- */
  function anchor(i, j) {
    const t = design.tables[i], node = tableEl(i), row = rowEl(i, j);
    return {left: t.x, right: t.x + node.offsetWidth, y: t.y + row.offsetTop + row.offsetHeight / 2};
  }

  function find(ref) {
    for (let i = 0; i < design.tables.length; i++) {
      const j = design.tables[i].columns.findIndex(c => `${design.tables[i].name}.${c.name}` === ref);
      if (j >= 0) return [i, j];
    }
    return null;
  }

  function curve(a, b) {             // from the FK row to the key row, leaving each table from the side that faces the other
    const aRight = a.right < b.left ? true : b.right < a.left ? false : true, bRight = a.right < b.left ? false : true;
    const x1 = aRight ? a.right : a.left, x2 = bRight ? b.right : b.left, d1 = aRight ? 60 : -60, d2 = bRight ? 60 : -60;
    return {path: `M${x1},${a.y} C${x1 + d1},${a.y} ${x2 + d2},${b.y} ${x2},${b.y}`, many: [x1 + d1 / 5, a.y - 5], one: [x2 + d2 / 5, b.y - 5]};
  }

  function lines(temp) {
    let out = '';
    design.tables.forEach((t, i) => t.columns.forEach((c, j) => {
      const to = c.ref && find(c.ref);
      if (!to) return;
      const k = curve(anchor(i, j), anchor(...to)), on = selected && selected[0] === i && selected[1] === j;
      out += `<g class="erd-link ${on ? 'on' : ''}" data-link="${i},${j}"><path class="hit" d="${k.path}"/><path class="line" d="${k.path}"/>
        <text x="${k.many[0]}" y="${k.many[1]}">∗</text><text x="${k.one[0]}" y="${k.one[1]}">1</text></g>`;
    }));
    if (temp) out += `<path class="temp" d="${temp}"/>`;
    svg.innerHTML = out;
    host.dispatchEvent(new CustomEvent('erd-select', {detail: selected && design.tables[selected[0]] ? describe(...selected) : ''}));
  }

  const describe = (i, j) => `${design.tables[i].name}.${design.tables[i].columns[j].name} → ${design.tables[i].columns[j].ref}`;

  /* ---------- pan, zoom, move, connect ---------- */
  function apply() { world.style.transform = `translate(${view.x}px,${view.y}px) scale(${view.z})`; }
  function point(ev) { const r = host.getBoundingClientRect(); return {x: (ev.clientX - r.left - view.x) / view.z, y: (ev.clientY - r.top - view.y) / view.z}; }

  function zoom(factor, cx = host.clientWidth / 2, cy = host.clientHeight / 2) {
    const z = Math.min(1.6, Math.max(0.3, view.z * factor)), k = z / view.z;
    view = {x: cx - (cx - view.x) * k, y: cy - (cy - view.y) * k, z};
    apply();
  }

  function wheel(ev) {
    ev.preventDefault();
    const r = host.getBoundingClientRect();
    zoom(ev.deltaY < 0 ? 1.1 : 1 / 1.1, ev.clientX - r.left, ev.clientY - r.top);
  }

  function fit() {
    if (!host.clientWidth || !design.tables.length) { view = {x: 20, y: 20, z: 1}; apply(); return; }
    const boxes = design.tables.map((t, i) => [t.x, t.y, t.x + tableEl(i).offsetWidth, t.y + tableEl(i).offsetHeight]);
    const x0 = Math.min(...boxes.map(b => b[0])), y0 = Math.min(...boxes.map(b => b[1]));
    const w = Math.max(...boxes.map(b => b[2])) - x0, h = Math.max(...boxes.map(b => b[3])) - y0;
    const z = Math.min(1, (host.clientWidth - 60) / w, (host.clientHeight - 60) / h);
    view = {x: (host.clientWidth - w * z) / 2 - x0 * z, y: (host.clientHeight - h * z) / 2 - y0 * z, z};
    apply(); lines();
  }

  function drag(move, up) {
    const end = ev => { window.removeEventListener('pointermove', move); window.removeEventListener('pointerup', end); if (up) up(ev); };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', end);
  }

  function down(ev) {
    if (ev.button !== 0) return;
    const table = ev.target.closest('.erd-table'), link = ev.target.closest('[data-link]');
    if (link) { selected = link.dataset.link.split(',').map(Number); lines(); return; }
    if (ev.target.classList.contains('erd-dot')) {
      ev.preventDefault();
      const i = +table.dataset.t, j = +ev.target.closest('[data-c]').dataset.c, a = anchor(i, j);
      host.classList.add('connecting');
      drag(m => { const p = point(m); lines(curve(a, {left: p.x, right: p.x, y: p.y}).path); }, up => {
        host.classList.remove('connecting');
        const target = document.elementFromPoint(up.clientX, up.clientY), other = target && target.closest('.erd-table');
        if (other && host.contains(other) && +other.dataset.t !== i) {
          const row = target.closest('[data-c]');
          connect([i, j], [+other.dataset.t, row ? +row.dataset.c : null]);
        } else lines();
      });
      return;
    }
    if (ev.target.closest('input, select, button')) return;
    const start = {x: ev.clientX, y: ev.clientY};
    let moved = false;
    if (table) {                                                  // move a table
      const t = design.tables[table.dataset.t], from = {x: t.x, y: t.y};
      ev.preventDefault();
      drag(m => {
        moved = true;
        t.x = Math.round(from.x + (m.clientX - start.x) / view.z); t.y = Math.round(from.y + (m.clientY - start.y) / view.z);
        table.style.left = `${t.x}px`; table.style.top = `${t.y}px`; lines();
      }, () => { if (moved) changed(); });
    } else {                                                      // pan the canvas
      const from = {x: view.x, y: view.y};
      ev.preventDefault();
      if (document.activeElement) document.activeElement.blur();
      if (selected) { selected = null; lines(); }
      drag(m => { view.x = from.x + m.clientX - start.x; view.y = from.y + m.clientY - start.y; apply(); });
    }
  }

  /* a = where the drag started, b = where it ended ([table, column], or [table, null] for "somewhere on the table") */
  function connect(a, b) {
    const column = ([i, j]) => design.tables[i].columns[j];
    if (b[1] === null) {                                          // dropped on a table, not a column: add the matching column there
      if (!isPK(column(a))) return lines();
      const t = design.tables[b[0]];
      const name = column(a).name === 'id' ? `${design.tables[a[0]].name.replace(/^dim_/, '')}_id` : column(a).name;
      let j = t.columns.findIndex(c => c.name === name);
      if (j < 0) j = t.columns.push({name, type: column(a).type, key: '', ref: ''}) - 1;
      b = [b[0], j];
    }
    // the arrow goes from the foreign key to the primary key, whichever end you started from
    const [fk, pk] = isPK(column(a)) && !isPK(column(b)) ? [b, a] : [a, b];
    column(fk).ref = `${design.tables[pk[0]].name}.${column(pk).name}`;
    setKey(column(fk), isPK(column(fk)));
    selected = null;
    render(); changed();
  }

  function unlink() {
    if (!selected) return;
    const c = design.tables[selected[0]].columns[selected[1]];
    c.ref = ''; setKey(c, isPK(c));
    selected = null;
    render(); changed();
  }

  /* ---------- editing ---------- */
  function addTable(at) {
    const n = design.tables.length, p = at || point({clientX: host.getBoundingClientRect().left + 40 + (n % 5) * 30, clientY: host.getBoundingClientRect().top + 40 + (n % 5) * 30});
    let k = n + 1;
    while (design.tables.some(t => t.name === `table_${k}`)) k++;
    design.tables.push({name: `table_${k}`, kind: n ? 'dimension' : 'fact', grain: '', x: Math.round(p.x), y: Math.round(p.y),
                        columns: [{name: 'id', type: 'bigint', key: 'PK', ref: ''}]});
    render(); changed();
    const name = tableEl(n).querySelector('[data-f=name]');
    name.focus(); name.select();
  }

  function addColumn(i) {
    design.tables[i].columns.push({name: '', type: '', key: '', ref: ''});
    render(); changed();
    rowEl(i, design.tables[i].columns.length - 1).querySelector('[data-f=name]').focus();
  }

  function input(ev) {
    const field = ev.target.dataset.f, table = ev.target.closest('.erd-table');
    if (!field || !table) return;
    const t = design.tables[table.dataset.t], row = ev.target.closest('[data-c]'), target = row ? t.columns[row.dataset.c] : t;
    if (target[field] === ev.target.value) return;
    const links = field === 'name' ? design.tables.flatMap(x => x.columns).filter(c => c.ref).map(c => [c, find(c.ref)]) : [];
    target[field] = ev.target.value;
    for (const [c, to] of links) if (to) c.ref = `${design.tables[to[0]].name}.${design.tables[to[0]].columns[to[1]].name}`;   // keep links on rename
    if (field === 'kind') table.className = `erd-table ${t.kind}`;
    lines(); changed();
  }

  function click(ev) {
    const act = ev.target.dataset.act, table = ev.target.closest('.erd-table');
    if (!act || !table) return;
    const i = +table.dataset.t, t = design.tables[i], row = ev.target.closest('[data-c]'), j = row ? +row.dataset.c : -1;
    if (act === 'addColumn') return addColumn(i);
    if (act === 'pk') setKey(t.columns[j], !isPK(t.columns[j]));
    if (act === 'delTable' && !confirm(`Delete table "${t.name}"?`)) return;
    if (act === 'delTable' || act === 'delColumn') {             // drop the links that pointed at what is going away
      const gone = (act === 'delTable' ? t.columns : [t.columns[j]]).map(c => `${t.name}.${c.name}`);
      design.tables.forEach(x => x.columns.forEach(c => { if (gone.includes(c.ref)) { c.ref = ''; setKey(c, isPK(c)); } }));
      if (act === 'delTable') design.tables.splice(i, 1); else t.columns.splice(j, 1);
    }
    selected = null;
    render(); changed();
  }

  /* ---------- tidy and SQL ---------- */
  function tidy() {                                               // facts in a middle column, everything else to the left and right of them
    const columns = [[], [], []];
    let side = 0;
    design.tables.forEach((t, i) => columns[t.kind === 'fact' ? 1 : side++ % 2 ? 2 : 0].push([t, i]));
    const used = columns.filter(c => c.length);
    let x = 0;
    for (const column of used) {
      let y = 0;
      for (const [t, i] of column) { t.x = x; t.y = y; y += tableEl(i).offsetHeight + 40; }
      x += 440;
    }
    render(); fit(); changed();
  }

  function sql() {
    const name = s => /^[a-z_][a-z0-9_]*$/i.test(s) ? s : `\`${s.replace(/`/g, '')}\``;
    return design.tables.map(t => {
      const pk = t.columns.filter(isPK).map(c => name(c.name));
      const rows = t.columns.map(c => `  ${name(c.name || 'column')} ${c.type || 'string'}${isPK(c) ? ' NOT NULL' : ''}`);
      if (pk.length) rows.push(`  PRIMARY KEY (${pk.join(', ')})`);
      t.columns.forEach(c => { const to = c.ref && find(c.ref); if (to) rows.push(`  FOREIGN KEY (${name(c.name)}) REFERENCES ${name(design.tables[to[0]].name)} (${name(design.tables[to[0]].columns[to[1]].name)})`); });
      return `${t.grain ? `-- one row per ${t.grain.replace(/^one row per /i, '').replace(/\n/g, ' ')}\n` : ''}CREATE TABLE ${name(t.name || 'table')} (\n${rows.join(',\n')}\n);`;
    }).join('\n\n');
  }

  return {init, set, fit, tidy, sql, unlink, addTable: () => addTable(), zoom: f => zoom(f)};
})();
