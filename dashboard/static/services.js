// The "what is running" box in the bottom-right corner of pages that need Docker.
(() => {
  const PAGES = {'/': ['spark', 'workers', 'play', 'walk', 'jupyter', 'sql', 'kafka'], '/learn/spark': ['spark'], '/learn/delta': ['spark'], '/learn/tuning': ['spark', 'workers'],
    '/walk': ['walk'], '/playground': ['play', 'jupyter'], '/code': ['spark', 'sql'], '/learn/sql': ['sql']};
  const mine = PAGES[location.pathname];
  if (!mine) return;                                  // the Kafka lab page has its own Start and Stop
  const box = document.createElement('details');
  box.className = 'services';
  box.open = localStorage.servicesOpen !== 'no';
  box.innerHTML = '<summary>Docker</summary><div></div>';
  box.ontoggle = () => localStorage.servicesOpen = box.open ? 'yes' : 'no';
  document.body.append(box);
  const list = box.querySelector('div'), title = box.querySelector('summary');
  let working = '', problem = '';

  async function draw() {
    let s;
    try { s = await (await fetch('/api/services')).json(); } catch { return; }
    if (!s.docker) { title.textContent = 'Docker: not running'; list.innerHTML = '<p>Open Docker Desktop first.</p>'; return; }
    const on = mine.filter(k => s.services[k].running).length;
    title.textContent = `Docker: ${on} of ${mine.length} running`;
    list.innerHTML = mine.map(k => {
      const v = s.services[k];
      return `<p><i class="${v.running ? 'on' : ''}"></i><span>${v.name}<small>${working === k ? 'working…' : v.running ? 'running' : 'off'}</small></span>
        <button class="ghost" data-k="${k}" data-a="${v.running ? 'stop' : 'start'}" ${working ? 'disabled' : ''}>${v.running ? 'Stop' : 'Start'}</button></p>`;
    }).join('') + (problem ? `<p class="bad"></p>` : '');
    if (problem) list.querySelector('.bad').textContent = problem;
  }

  box.addEventListener('click', async e => {
    const {k, a} = e.target.dataset;
    if (!k || working) return;
    working = k; problem = ''; draw();
    try {
      const token = async () => (await (await fetch('/playground', {cache: 'no-store'})).text()).match(/name="dash-token" content="([^"]+)"/)[1];
      const r = await (await fetch(`/api/services/${k}/${a}`, {method: 'POST', headers: {'X-Dash-Token': await token()}})).json();
      problem = r.error || '';
      if (r.url) window.open(r.url, 'jupyter');
    } catch { problem = 'Could not reach the app.'; }
    working = ''; draw();
  });

  draw();
  setInterval(() => document.hidden || working || draw(), 5000);
})();
