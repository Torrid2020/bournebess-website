const $ = s => document.querySelectorAll(s);
const header = document.querySelector('header');
const menu = document.querySelector('.menu');
menu.addEventListener('click', () => menu.setAttribute('aria-expanded', header.classList.toggle('open')));

// menu row hides going down, returns going up
let last = 0;
addEventListener('scroll', () => {
  const y = scrollY;
  if (Math.abs(y - last) < 8) return;
  header.classList.toggle('compact', y > last && y > 200);
  last = y;
}, { passive: true });

// hero slides
const slides = $('.slide');
let s = 0;
if (slides.length) setInterval(() => {
  slides[s].classList.remove('on');
  s = (s + 1) % slides.length;
  slides[s].classList.add('on');
}, 4500);

// tabbed full-width section
$('.tabs button').forEach(b => b.addEventListener('click', () => {
  $('.tabs button').forEach(x => x.classList.toggle('on', x === b));
  const area = b.closest('.areas');
  area.style.setProperty('--bg', `url(${b.dataset.img})`);
  const link = area.querySelector('h2 a');
  link.href = b.dataset.url;
  link.textContent = b.textContent + ' \u203a';
}));

// accordion with timed orange line
const items = [...$('.item')];
const show = item => {
  items.forEach(x => x.classList.toggle('on', x === item));
  document.querySelector('.shot').src = item.dataset.img;
};
items.forEach(item => {
  item.querySelector('button').addEventListener('click', () => show(item));
  item.addEventListener('animationend', () => show(items[(items.indexOf(item) + 1) % items.length]));
});

// scroll-driven sections: words light up, cards slide sideways, slides change
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const para = document.querySelector('.reveal');
let words = [];
if (para && !still) {
  para.innerHTML = para.textContent.split(' ').map(w => `<span>${w}</span>`).join(' ');
  words = [...para.children];
}
const clamp = n => Math.min(1, Math.max(0, n));
const progress = pin => clamp((53 - pin.getBoundingClientRect().top) / (pin.offsetHeight - pin.firstElementChild.offsetHeight || 1));
function onScroll() {
  if (words.length) {
    const p = clamp((innerHeight * 0.9 - para.getBoundingClientRect().top) / (innerHeight * 0.5));
    words.forEach((w, i) => w.style.opacity = i / words.length < p ? 1 : 0.2);
  }
  if (innerWidth <= 760) return;
  $('.rail-pin').forEach(pin => {
    const rail = pin.querySelector('.rail');
    rail.scrollLeft = progress(pin) * (rail.scrollWidth - rail.clientWidth);
  });
  $('.slides-pin').forEach(pin => {
    const rows = pin.querySelectorAll('.row');
    const n = Math.min(rows.length - 1, Math.floor(progress(pin) * rows.length));
    rows.forEach((r, i) => r.classList.toggle('on', i === n));
  });
}
addEventListener('scroll', onScroll, { passive: true });
onScroll();

const form = document.getElementById('contact');
if (form) form.addEventListener('submit', e => {
  e.preventDefault();
  const d = new FormData(form);
  const body = `Name: ${d.get('name')}\nPhone: ${d.get('phone')}\n\n${d.get('message')}`;
  location.href = `mailto:info@bournebess.com?subject=${encodeURIComponent('Enquiry: ' + d.get('topic'))}&body=${encodeURIComponent(body)}`;
});
