const list = document.getElementById('posts');
const article = document.getElementById('post');
const make = (tag, text, parent) => {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (parent) parent.append(el);
  return el;
};

for (const post of window.POSTS || []) {
  const card = make('a', '', list);
  card.className = 'card';
  card.href = '#' + post.id;
  const img = make('img', '', card);
  img.src = post.image;
  img.alt = '';
  const text = make('div', '', card);
  make('span', post.date, text);
  make('h3', post.title, text);
  make('p', post.summary, text);
}

function render() {
  const post = (window.POSTS || []).find(p => '#' + p.id === location.hash);
  list.hidden = !!post;
  article.hidden = !post;
  article.replaceChildren();
  if (!post) return;
  const back = make('a', '\u2190 All posts', article);
  back.href = '#';
  back.className = 'back';
  make('small', post.date, article);
  make('h2', post.title, article);
  const img = make('img', '', article);
  img.src = post.image;
  img.alt = '';
  post.body.forEach(t => make('p', t, article));
  list.closest('section').scrollIntoView();
}
addEventListener('hashchange', render);
render();
