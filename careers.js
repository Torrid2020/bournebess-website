const jobs = window.JOBS || [];
const make = (tag, text, parent, cls) => {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (cls) el.className = cls;
  parent.append(el);
  return el;
};
const picks = { team: 'team', type: 'type', loc: 'location' };
for (const [id, key] of Object.entries(picks))
  [...new Set(jobs.map(j => j[key]))].sort().forEach(v => make('option', v, document.getElementById(id)));

function showJobs() {
  const q = document.getElementById('q').value.trim().toLowerCase();
  const found = jobs.filter(j => j.title.toLowerCase().includes(q) &&
    Object.entries(picks).every(([id, key]) => !document.getElementById(id).value || j[key] === document.getElementById(id).value));
  const list = document.getElementById('list');
  list.replaceChildren();
  if (!found.length) return make('p', jobs.length ? 'No roles match your search.' : 'There are no open roles right now.', list, 'none');
  const filtering = q || Object.keys(picks).some(id => document.getElementById(id).value);
  for (const team of [...new Set(found.map(j => j.team))].sort()) {
    const mine = found.filter(j => j.team === team);
    const box = make('details', '', list);
    box.open = !!filtering;
    const head = make('summary', '', box);
    make('h3', team, head);
    make('span', mine.length + ' open role(s)', head);
    for (const job of mine) {
      const row = make('div', '', box, 'role');
      const info = make('div', '', row);
      make('strong', job.title, info);
      make('span', job.type + ' \u00b7 ' + job.location, info);
      make('a', 'Apply', row, 'cbtn').href = 'mailto:info@bournebess.com?subject=' + encodeURIComponent('Application: ' + job.title);
    }
  }
}
['q', 'team', 'type', 'loc'].forEach(id => document.getElementById(id).addEventListener('input', showJobs));
showJobs();

for (const post of (window.POSTS || []).slice(0, 3)) {
  const a = make('a', '', document.getElementById('news'));
  a.href = 'blog.html#' + post.id;
  const img = make('img', '', a);
  img.src = post.image;
  img.alt = '';
  make('h3', post.title, a);
  make('span', 'Read more', a);
}
