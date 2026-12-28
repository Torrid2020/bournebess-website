import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
(OUT / "img").mkdir(parents=True, exist_ok=True)

# ---------- artwork (original SVG drawings) ----------
def svg(name, top, bottom, body, w=1200, h=600):
    (OUT / "img" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
        f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
        f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#s)"/>{body}</svg>',
        encoding="utf-8")

def panel(x, y, s=1.0):
    cells = "".join(f'<rect x="{6+c*36}" y="{6+r*30}" width="32" height="26" fill="#1d4f8c"/>' for c in range(6) for r in range(3))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M90 100h50v60h-50z" fill="#8795a5"/>'
            f'<g transform="skewX(-14)"><rect width="226" height="100" rx="4" fill="#dce6f0"/>{cells}</g></g>')

def cabinet(x, y, w=150, h=260):
    lines = "".join(f'<path d="M{x} {y+h*i/4}h{w}" stroke="#c5ced8" stroke-width="3"/>' for i in range(1, 4))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#eef2f6"/>{lines}'
            f'<rect x="{x+w/2-25}" y="{y+18}" width="50" height="7" rx="3" fill="#ff8200"/>')

def pylon(x, y, h=300):
    return (f'<g stroke="#e8eef5" stroke-width="5" fill="none"><path d="M{x-60} {y}L{x} {y-h}L{x+60} {y}M{x-45} {y-h*.25}L{x+30} {y-h*.5}'
            f'M{x+45} {y-h*.25}L{x-30} {y-h*.5}M{x-60} {y-h*.75}h120M{x-45} {y-h*.9}h90"/></g>')

def person(x, y, shirt, hat="#ff8200"):
    return (f'<circle cx="{x}" cy="{y}" r="34" fill="#8a5a3b"/><path d="M{x-40} {y-12}a40 40 0 0 1 80 0z" fill="{hat}"/>'
            f'<path d="M{x-65} {y+180}V{y+90}q0-50 65-50t65 50v90z" fill="{shirt}"/>')

def house(x, y):
    return (f'<g transform="translate({x},{y})"><path d="M0 70L90 0l90 70v100H0z" fill="#f4ead8"/><path d="M-10 74L90-6l100 80" stroke="#a8523b" stroke-width="14" fill="none"/>'
            '<g fill="#ffcf6b"><rect x="28" y="90" width="40" height="36"/><rect x="112" y="90" width="40" height="36"/></g></g>')

sun = '<circle cx="900" cy="250" r="70" fill="#fff6d8"/><circle cx="900" cy="250" r="120" fill="#fff6d8" opacity=".3"/>'
hills = '<path d="M0 430Q250 330 520 420T1200 390V600H0Z" fill="#3c7a57"/><path d="M0 500Q330 420 700 490T1200 470V600H0Z" fill="#285a40"/>'
ground = '<rect y="500" width="1200" height="100" fill="#0d1b30"/>'
bench = '<rect y="430" width="1200" height="30" fill="#a8825a"/><rect y="460" width="1200" height="140" fill="#1c2b41"/>'
lines = '<path d="M250 230Q600 320 950 230M250 275Q600 365 950 275" stroke="#e8eef5" stroke-width="3" fill="none"/>'

svg("homes", "#1b2a4a", "#e8955a", hills + house(360, 320) + house(620, 350) + panel(130, 400) + cabinet(880, 350, 90, 160))
svg("solar", "#7cc0ee", "#eaf6ff", sun + hills + panel(150, 370, 1.4) + panel(520, 380, 1.4) + panel(330, 440, 1.6))
svg("bess", "#0d1b30", "#4a78ad", ground + "".join(cabinet(250 + i * 190, 210, 160, 290) for i in range(4)))
svg("lithium", "#14233b", "#35598a", ground + "".join(
    f'<rect x="{360+i*170}" y="180" width="140" height="320" rx="20" fill="#e9eef4"/><rect x="{405+i*170}" y="155" width="50" height="30" rx="6" fill="#aab6c4"/>'
    f'<path d="M{445+i*170} 260l-40 90h28l-10 70 45-100h-28l14-60z" fill="#ff8200"/>' for i in range(3)))
svg("substation", "#27476f", "#f2b77c", ground + pylon(250, 500) + pylon(950, 500) + lines +
    '<g fill="#cfd8e3"><rect x="430" y="390" width="130" height="110"/><rect x="620" y="370" width="150" height="130"/></g>'
    '<g fill="#8795a5"><rect x="450" y="350" width="14" height="40"/><rect x="520" y="350" width="14" height="40"/><rect x="650" y="320" width="14" height="50"/><rect x="725" y="320" width="14" height="50"/></g>')
svg("electricians", "#dce9f5", "#b9d0e6", person(330, 250, "#1d4f8c") + cabinet(700, 140, 190, 290) + bench)
svg("beginners", "#fdeed7", "#f8d29b", person(400, 250, "#3c7a57") + person(640, 270, "#1d4f8c") + panel(800, 330) + bench)
svg("leavers", "#e3f2e6", "#bfe0c6", person(300, 270, "#ff8200", "#1d4f8c") + person(520, 250, "#27476f") + person(740, 280, "#7a4b8f") + bench)

# ---------- shared layout ----------
PRODUCTS = [
    ("solar", "solar", "Solar Panels", "Solar panels assembled from parts we make and parts sourced mainly from UK companies."),
    ("bess", "bess", "BESS", "Battery Energy Storage Systems, built to store power and release it when it is needed."),
    ("lithium", "lithium", "Lithium Batteries", "Lithium battery packs built up from cells and parts for homes, businesses and storage systems."),
    ("substations", "substation", "Substations", "Substation components assembled into units for distributing electricity."),
]
TRAINING = [
    ("electricians", "electricians", "Qualified Electricians", "Add solar, battery and substation assembly to the trade skills you already have."),
    ("non-qualified", "beginners", "Non-qualified", "Learn hands-on parts assembly step by step, starting from the basics."),
    ("school-leavers", "leavers", "School Leavers", "A first step into the energy industry, learning how parts become completed units."),
]
NAV = [("index", "Home"), ("about", "About"), ("products", "Products"), ("training", "Training"), ("blog", "Blog"), ("contact", "Contact")]
MEGA = {"products": ("All Products", PRODUCTS), "training": ("All Training", TRAINING)}

def page(name, title, main):
    items = ""
    for key, label in NAV:
        mega = ""
        if key in MEGA:
            head, rows = MEGA[key]
            side = "".join(f'<a href="{key}.html#{a}">{t}</a>' for a, _, t, _ in rows)
            tiles = "".join(f'<a href="{key}.html#{a}"><img src="img/{i}.svg" alt="">{t}</a>' for a, i, t, _ in rows)
            mega = f'<div class="mega"><div class="side"><a class="all" href="{key}.html">{head} &rsaquo;</a>{side}</div><div class="tiles">{tiles}</div></div>'
        cur = ' aria-current="page"' if key == name else ""
        items += f'<li><a href="{key}.html"{cur}>{label}</a>{mega}</li>'
    cols = [("Company", [("about.html", "About us"), ("blog.html", "Blog"), ("careers.html", "Careers"), ("contact.html", "Contact")]),
            ("Manufacturing", [(f"products.html#{a}", t) for a, _, t, _ in PRODUCTS]),
            ("Training", [(f"training.html#{a}", t) for a, _, t, _ in TRAINING])]
    foot = "".join(f'<div><h4>{h}</h4>' + "".join(f'<a href="{u}">{t}</a>' for u, t in l) + "</div>" for h, l in cols)
    (OUT / f"{name}.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | BourneBess</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<p style="position:fixed;left:0;right:0;bottom:0;z-index:999;margin:0;padding:6px 12px;background:#222;color:#fff;font-size:12px;text-align:center">DRAFT for owner approval. Not the live website; details are not confirmed.</p>
<header>
  <div class="top">
    <button class="menu" aria-label="Menu" aria-expanded="false">&#9776;</button>
    <span class="lang">&#127760; Global EN</span>
    <a class="logo" href="index.html">BOURNEBESS</a>
    <a class="enquire" href="contact.html">ENQUIRE</a>
  </div>
  <nav><ul>{items}</ul></nav>
</header>
<main>
{main}
</main>
<footer>
  <div class="cols">{foot}</div>
  <a class="logo" href="index.html">BOURNEBESS</a>
  <p>UK manufacturer. &copy; 2026 BourneBess. All Rights Reserved.</p>
</footer>
<a class="up" href="#" aria-label="Back to top">&#8593;</a>
<script src="main.js"></script>
</body>
</html>
""", encoding="utf-8")

def banner(img, title, text, link, label, anchor=""):
    i = f' id="{anchor}"' if anchor else ""
    return (f'<section class="banner"{i} style="background-image:linear-gradient(#06122699,#06122600 65%),url(img/{img}.svg)">'
            f'<h2>{title}</h2><p>{text}</p><a class="btn" href="{link}">{label}</a></section>')

def lead(img, title, text):
    return (f'<section class="lead" style="background-image:linear-gradient(#0000,#000a),url(img/{img}.svg)">'
            f'<h1>{title}</h1><p>{text}</p></section>')

def rows(items):
    return "".join(f'<section class="row" id="{a}"><div><small>Training</small><h2>{t}</h2><p>{x}</p>'
                   f'<a class="btn line" href="contact.html">Apply Now</a></div><img src="img/{i}.svg" alt=""></section>' for a, i, t, x in items)

# ---------- home, section for section ----------
SLIDES = [("homes", "From power that lights up our homes"), ("bess", "To storage that keeps it on"),
          ("substation", "To substations that carry it further"), ("beginners", "And the people who build it all")]
SKY = {"homes": "#1b2a4a", "bess": "#0d1b30", "substation": "#27476f", "beginners": "#fdeed7"}
hero = '<section class="hero">' + "".join(
    f'<div class="slide{" on" if n == 0 else ""}" style="--art:url(img/{i}.svg);--sky:{SKY[i]}"><p>{t}</p></div>'
    for n, (i, t) in enumerate(SLIDES)) + "</section>"

stack = ('<div class="stack">'
         + banner("solar", "Solar Panels", "Built and assembled in the UK from mostly UK-made components.", "products.html#solar", "Explore More")
         + banner("bess", "Battery Energy Storage Systems", "Store power. Use it when you need it.", "products.html#bess", "Explore More")
         + banner("lithium", "Lithium Batteries", "Built up from cells and parts.", "products.html#lithium", "Explore More")
         + banner("substation", "Substations", "Components assembled into units for distributing electricity.", "products.html#substations", "Explore More")
         + "</div>")

AREAS = [(i, t, f"products.html#{a}") for a, i, t, _ in PRODUCTS] + [("electricians", "Training", "training.html")]
areas = (f'<section class="areas" style="--bg:url(img/{AREAS[0][0]}.svg)">'
         f'<div class="areatext"><h2><a href="{AREAS[0][2]}">{AREAS[0][1]} &rsaquo;</a></h2>'
         '<a href="products.html">Products &rsaquo;</a><a href="training.html">Training &rsaquo;</a><a href="contact.html">Contact &rsaquo;</a></div>'
         '<div class="tabs">' + "".join(
             f'<button{" class=on" if n == 0 else ""} data-img="img/{i}.svg" data-url="{u}">{t}</button>' for n, (i, t, u) in enumerate(AREAS))
         + "</div></section>")

stories = ('<section class="stories"><h2 class="title">Training Builds Futures</h2><div class="split"><div class="acc">'
           + "".join(f'<div class="item{" on" if n == 0 else ""}" data-img="img/{i}.svg"><button>{t}<i></i></button>'
                     f'<div class="body"><h3>{x}</h3><a class="btn line" href="training.html#{a}">Explore More</a></div></div>'
                     for n, (a, i, t, x) in enumerate(TRAINING))
           + f'</div><img class="shot" src="img/{TRAINING[0][1]}.svg" alt=""></div></section>')

STEPS = [("lithium", "UK Components", "about.html"), ("electricians", "Parts Assembly", "about.html"),
         ("substation", "Completed Units", "products.html"), ("leavers", "Skills Training", "training.html")]
rail = ('<section class="pin rail-pin"><div class="stick commit"><h2 class="title">From Parts to Power</h2><div class="rail">'
        + "".join(f'<div class="tile" style="background-image:linear-gradient(#000a,#0000 60%),url(img/{i}.svg)"><h3>{t}</h3><a class="btn" href="{u}">Explore More</a></div>' for i, t, u in STEPS)
        + '</div></div></section>')

MISSION = [("solar", "About BourneBess", "Built by Hand,<br>Powering Life", "about.html"),
           ("electricians", "Training", "Skills That<br>Stay With You", "training.html"),
           ("bess", "Manufacturing", "From Parts to<br>Complete Products", "products.html")]
mission = ('<section class="pin slides-pin"><div class="stick commit">'
           + "".join(f'<div class="row flush{" on" if n == 0 else ""}"><div><small>{k}</small><h2>{t}</h2>'
                     f'<a class="btn line" href="{u}">Explore More</a></div><img src="img/{i}.svg" alt=""></div>' for n, (i, k, t, u) in enumerate(MISSION))
           + '</div></section>')

FIGURES = [("70%", "About this share of components is UK made"), ("150+", "People employed in the UK"), ("4", "Product lines")]
intro = ('<section class="intro"><h2>Power Built Here</h2><i></i>'
         '<p class="reveal">BourneBess is a UK manufacturer of solar panels, battery storage, lithium batteries and substations. We build some parts ourselves and source others, mainly from UK companies. About 70% of components are UK made and less than 30% come from abroad. We employ over 150 people in the UK and train many more through apprenticeships.</p>'
         '<div class="figures">' + "".join(f'<div><b>{n}</b><span>{t}</span></div>' for n, t in FIGURES) + '</div></section>')

def news(img, tag, title, url, big=""):
    return f'<a class="card{big}" href="{url}"><img src="img/{img}.svg" alt=""><div><span>{tag}</span><h3>{title}</h3></div></a>'

grid = ('<section class="commit"><h2 class="title">Explore BourneBess</h2><div class="news">'
        + news("homes", "About", "A UK manufacturer creating jobs, skills and complete products", "about.html", " big")
        + news("substation", "Products", "Substation component assembly", "products.html#substations")
        + news("electricians", "Training", "Courses for qualified electricians", "training.html#electricians")
        + news("leavers", "Training", "A start for school leavers", "training.html#school-leavers")
        + news("bess", "Blog", "News and guides from BourneBess", "blog.html")
        + "</div></section>")

page("index", "Home", hero + stack + intro + areas + stories + rail + mission + grid)

page("about", "About",
     lead("solar", "About BourneBess", "A UK manufacturing company.")
     + """<section class="prose"><h2>Who we are</h2>
<p>BourneBess is a manufacturing company. We make solar panels, Battery Energy Storage Systems, lithium batteries and substations.</p>
<h2>How we make our products</h2>
<p>We build some of the parts ourselves and outsource others, mainly to UK companies. About 70% of the components are made in the UK, by us and by UK firms, and less than 30% come from other countries. We then assemble them into complete products.</p>
<h2>Jobs and apprenticeships</h2>
<p>This way of working creates value in the UK. We employ over 150 people in the industry here and train many people through apprenticeships.</p>
<p>Our training is open to qualified electricians, non-qualified people and school leavers.</p></section>"""
     + rail)

page("products", "Products",
     lead("substation", "Manufacturing", "CKD Components Assembly, with about 70% of components UK made")
     + '<div class="stack">' + "".join(banner(i, t, x, "contact.html", "Enquire", a) for a, i, t, x in PRODUCTS) + "</div>")

page("training", "Training", lead("beginners", "Training", "Parts assembly into completed units, including apprenticeships.") + rows(TRAINING))

page("blog", "Blog",
     lead("bess", "Blog", "News and guides from BourneBess.")
     + '''<section class="commit"><div id="posts" class="posts"></div><article id="post" class="prose" hidden></article></section>
<script src="posts.js"></script>
<script src="blog.js"></script>''')

# posts.js belongs to the owner once it exists: a rebuild never overwrites it
if not (OUT / "posts.js").exists():
    (OUT / "posts.js").write_text("""// BLOG POSTS. To add one: copy a block from { to }, paste it at the top of the list and change the words.
// id: a short unique name with no spaces.  image: a picture in the img folder.  body: one line per paragraph.
window.POSTS = [
  {
    id: "what-is-ckd",
    title: "What does CKD assembly mean?",
    date: "Sample post",
    image: "img/lithium.svg",
    summary: "CKD stands for completely knocked down: a product supplied as parts, then assembled.",
    body: [
      "CKD stands for completely knocked down. A product arrives as separate parts and is assembled into a finished unit where it is needed.",
      "Assembly work includes checking the parts, fitting them together in the right order and testing the finished unit."
    ]
  },
  {
    id: "what-is-bess",
    title: "What is a Battery Energy Storage System?",
    date: "Sample post",
    image: "img/bess.svg",
    summary: "A BESS stores electricity so that it can be used later.",
    body: [
      "A Battery Energy Storage System, or BESS, stores electricity in batteries and releases it when it is needed.",
      "It can be charged from solar panels or from the grid, and can supply power when the sun has set or the grid is down, depending on how it is installed."
    ]
  },
  {
    id: "starting-in-assembly",
    title: "Thinking about assembly training?",
    date: "Sample post",
    image: "img/leavers.svg",
    summary: "Who the courses are for and how to ask about a place.",
    body: [
      "BourneBess training is about assembling parts into completed units. There are routes for qualified electricians, non-qualified people and school leavers.",
      "To ask about a place, use the form on the Contact page."
    ]
  }
];
""", encoding="utf-8")

(OUT / "blog.js").write_text("""const list = document.getElementById('posts');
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
  const back = make('a', '\\u2190 All posts', article);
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
""", encoding="utf-8")

# ---------- careers (layout follows the reference careers page) ----------
svg("team", "#17324f", "#5b86b4", "".join(
    person(70 + i * 118 + (r % 2) * 55, 250 + r * 85, ["#1d4f8c", "#3c7a57", "#f4b213", "#27476f", "#7a4b8f", "#e9eef4"][(i + r * 2) % 6], ["#ff8200", "#f4b213", "#e9eef4"][(i + r) % 3])
    for r in range(3) for i in range(10)) + '<rect y="520" width="1200" height="80" fill="#0d1b30"/>')

def job_row(img, tone, title, text, flip=False):
    return (f'<div class="who{" flip" if flip else ""}"><img src="img/{img}.svg" alt="" style="background:{tone}">'
            f'<div><h3>{title}</h3><p>{text}</p></div></div>')

VALUES = [("#14263c", "We work as one team", "Everyone on the floor and in the office is heard. A good idea can come from anyone."),
          ("#284d75", "We build trust", "We are honest with each other, give useful feedback and help each other learn."),
          ("#3872ae", "We take ownership", "If it is our unit or our task, we see it through."),
          ("#c3d4e6", "We stay curious", "We ask why, try better ways and keep learning new skills."),
          ("#ffffff", "Safety and quality first", "We would rather do it right than do it fast.")]

FAQS = [("Do I need experience to apply?", "It depends on the role. BourneBess also offers training for non-qualified people and school leavers."),
        ("How do I apply?", "Choose a role and press Apply. Your email app opens so you can attach your CV and send it."),
        ("What if there is no suitable role?", "You can still send us your CV using the Contact page."),
        ("Is training the same as a job?", "No. Training and employment are separate. A place on a course does not by itself mean a job offer.")]

page("careers", "Careers",
     '<link rel="stylesheet" href="careers.css">'
     '<section class="chero" style="background-image:linear-gradient(#0000 35%,#000b),url(img/team.svg)"><div><h1>Build the power<br>people rely on</h1><a class="cbtn" href="#jobs">Join the team</a></div></section>'
     '<div class="careers">'
     '<section class="soft say"><h2>BourneBess is a UK manufacturer, building dependable energy equipment and the skills behind it.</h2><img class="wide" src="img/homes.svg" alt=""></section>'
     '<section class="say"><h2>Our people share a common set of values, and learn by doing the work together.</h2><p>We employ over 150 people in the UK and train many through apprenticeships.</p>'
     '<div class="strip"><i></i><img src="img/electricians.svg" alt=""><img src="img/beginners.svg" alt=""><img src="img/leavers.svg" alt=""></div></section>'
     '<section class="people">'
     + job_row("electricians", "#3872ae", "Assembly", "Turn parts into complete products, checking each one as you go.")
     + job_row("beginners", "#f4b213", "Training", "Show others how parts become finished products, safely and in the right order.", True)
     + job_row("leavers", "#14263c", "Starting out", "New to the trade? Learn alongside people who do the work every day.")
     + '</section><section class="soft values"><h2>Our values</h2><p>At BourneBess we believe that:</p><div>'
     + "".join(f'<article style="background:{c}"><b></b><h3>{t}</h3><p>{x}</p></article>' for c, t, x in VALUES)
     + '</div></section>'
     '<section class="jobs" id="jobs"><h2>Find your next job at BourneBess</h2><input id="q" type="search" placeholder="Search for a role..." aria-label="Search for a role">'
     '<div class="filters"><select id="team" aria-label="Team"><option value="">Teams</option></select><select id="type" aria-label="Employment type"><option value="">Employment Type</option></select>'
     '<select id="loc" aria-label="Location"><option value="">Locations</option></select></div><div id="list"></div></section>'
     '<section class="faq"><div><small>FAQ</small><h2>Your questions about working at BourneBess</h2></div><div>'
     + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
     + '</div></section>'
     '<section class="soft news3"><div class="head"><h2>From our blog</h2><a href="blog.html">See all articles</a></div><div id="news"></div></section>'
     '</div><script src="posts.js"></script><script src="jobs.js"></script><script src="careers.js"></script>')

# jobs.js belongs to the owner once it exists
if not (OUT / "jobs.js").exists():
    (OUT / "jobs.js").write_text("""// OPEN ROLES. Add a line per vacancy. Delete the SAMPLE lines before the site goes live.
// If the list is empty, the page says there are no open roles.
window.JOBS = [
  { title: "SAMPLE: Assembly Technician", team: "Manufacturing", type: "Full Time", location: "To be confirmed" },
  { title: "SAMPLE: Qualified Electrician", team: "Manufacturing", type: "Full Time", location: "To be confirmed" },
  { title: "SAMPLE: Training Instructor", team: "Training", type: "Full Time", location: "To be confirmed" },
  { title: "SAMPLE: Assembly Intern", team: "Manufacturing", type: "Intern", location: "To be confirmed" }
];
""", encoding="utf-8")

(OUT / "careers.js").write_text("""const jobs = window.JOBS || [];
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
      make('span', job.type + ' \\u00b7 ' + job.location, info);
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
""", encoding="utf-8")

(OUT / "careers.css").write_text("""@import url(https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap);
.chero,.careers{font-family:"IBM Plex Sans","Segoe UI",sans-serif;color:#021526}
.chero{height:calc(100vh - 107px);min-height:440px;background-size:cover;background-position:center;display:flex;align-items:flex-end;padding:0 5vw 56px}
.chero h1{color:#fff;font-size:clamp(34px,4.7vw,64px);font-weight:600;line-height:1.2;margin-bottom:24px}
.cbtn{display:inline-block;background:#f4b213;color:#021526;border-radius:4px;padding:12px 20px;font-weight:600;font-size:16px}
.cbtn:hover{background:#ffc433}
.careers section{padding:64px 5vw}
.careers .soft{background:#f1f5f7}
.careers h2{font-size:clamp(28px,3.5vw,48px);font-weight:600;text-align:center}
.say{text-align:center}
.say h2{max-width:970px;margin:0 auto 24px}
.say p{max-width:520px;margin:0 auto 32px;font-size:19px}
.wide{width:100%;height:clamp(240px,50vw,620px);object-fit:cover;border-radius:24px;margin-top:24px}
.strip{display:grid;grid-template-columns:1fr 2fr 2fr 1fr;gap:8px;height:clamp(130px,20vw,280px)}
.strip>*{width:100%;height:100%;object-fit:cover;border-radius:20px}
.strip i{background:radial-gradient(circle at 0 50%,#3872ae 48%,#0000 49%),radial-gradient(circle at 100% 50%,#3872ae 48%,#0000 49%)}
.who{display:grid;grid-template-columns:366px 1fr;gap:52px;align-items:center;max-width:1030px;margin:0 auto 40px}
.who img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:28px}
.who.flip{grid-template-columns:1fr 366px}.who.flip img{order:2}
.who h3{font-size:28px;font-weight:600;margin-bottom:12px}
.who p{font-size:19px;font-weight:500}
.values>p{text-align:center;color:#284d75;font-weight:600;margin:10px 0 32px}
.values>div{display:grid;grid-template-columns:repeat(6,1fr);gap:24px}
.values article{grid-column:span 2;border-radius:32px;padding:32px;color:#fff;min-height:290px}
.values article:nth-child(n+4){grid-column:span 3;color:#021526}
.values article b{display:block;width:96px;height:32px;margin-bottom:40px;background:radial-gradient(circle,currentColor 70%,#0000 72%) 0/32px 32px;opacity:.6}
.values h3{font-size:clamp(22px,2.3vw,31px);font-weight:600;margin-bottom:14px}
.jobs input{display:block;width:min(580px,100%);margin:32px auto 14px;border:1px solid #021526;border-radius:40px;padding:13px 22px}
.filters{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-bottom:40px}
.filters select{width:auto;border:0;background:#f1f5f7;border-radius:30px;padding:8px 14px;font-weight:600;font-size:13px}
#list details{border-top:1px solid #9aa7b4}
#list details:last-child{border-bottom:1px solid #9aa7b4}
#list summary{display:flex;align-items:center;gap:16px;padding:24px 0;cursor:pointer;list-style:none}
#list summary h3{flex:1;font-size:22px;font-weight:600}
#list summary::after{content:"\\25be"}
#list details[open] summary::after{content:"\\25b4"}
.role{display:flex;justify-content:space-between;align-items:center;gap:16px;background:#f1f5f7;border-radius:12px;padding:16px 20px;margin-bottom:10px}
.role strong,.role span{display:block}
.none{text-align:center}
.faq{display:grid;grid-template-columns:2fr 3fr;gap:40px}
.faq h2{text-align:left;margin-top:14px}
.faq small{color:#284d75;font-weight:600}
.faq details{border:1px solid #cdd5dd;border-radius:8px;margin-bottom:14px;padding:0 16px}
.faq summary{display:flex;justify-content:space-between;gap:12px;padding:16px 0;font-weight:600;cursor:pointer;list-style:none}
.faq summary::after{content:"+";font-size:22px;line-height:1;color:#7b8a99}
.faq details[open] summary::after{content:"\\2212"}
.faq details p{padding-bottom:16px}
.head{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:32px}
.head h2{text-align:left}
.head a{border:1px solid #021526;border-radius:4px;padding:10px 16px;font-weight:600;font-size:14px;white-space:nowrap}
#news{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
#news a{background:#284d75;color:#fff;border-radius:16px;overflow:hidden;padding-bottom:22px}
#news img{width:100%;height:190px;object-fit:cover}
#news h3{font-size:21px;font-weight:600;padding:22px 22px 14px}
#news span{padding:0 22px;text-decoration:underline}
@media(max-width:760px){
.chero{height:calc(100vh - 53px);padding:0 18px 80px}
.careers section{padding:44px 16px}
.who,.who.flip{grid-template-columns:1fr;gap:18px}.who.flip img{order:0}
.values article,.values article:nth-child(n+4){grid-column:span 6;min-height:0}
.strip{grid-template-columns:1fr 1fr 1fr}.strip i{display:none}
.faq,#news{grid-template-columns:1fr}
}
""", encoding="utf-8")

page("contact", "Contact",
     """<section class="prose"><h1>Contact us</h1><p>Ask about our products or training. Fill in the form and your email app will open with the message ready to send.</p>
<form id="contact">
<label>Your name<input name="name" required></label>
<label>Phone<input name="phone" type="tel"></label>
<label>I am interested in<select name="topic">
<option>Solar Panels</option><option>BESS</option><option>Lithium Batteries</option><option>Substations</option>
<option>Training: Qualified Electrician</option><option>Training: Non-qualified</option><option>Training: School Leaver</option></select></label>
<label>Message<textarea name="message" rows="5" required></textarea></label>
<button class="btn" type="submit">Send</button>
</form>
<p>Email: <a href="mailto:info@bournebess.com">info@bournebess.com</a></p></section>""")

# sizes below follow the reference layout measured at a 1366px wide window
(OUT / "style.css").write_text("""*{box-sizing:border-box;margin:0;padding:0}
:root{--o:#ff8200;--g:#606060;--side:5.2vw;--r:2.083vw}
html{scroll-behavior:smooth}
body{font-family:Montserrat,"Segoe UI",Arial,sans-serif;color:var(--g);line-height:1.5;background:#fff}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;cursor:pointer}
img{max-width:100%;display:block}
h1,h2,h3{font-weight:500;line-height:1.2}
header{position:fixed;left:0;right:0;top:0;z-index:20;background:#fff;transition:background .3s}
.top{display:flex;align-items:center;justify-content:center;position:relative;height:53px;font-size:12.8px}
.lang{position:absolute;left:43px}
.enquire{position:absolute;right:43px;font-weight:500;font-size:11.4px}
.logo{color:var(--o);font-weight:800;letter-spacing:.08em;font-size:20px}
.menu{display:none;position:absolute;left:14px;background:none;border:0;font-size:22px}
nav ul{display:flex;justify-content:center;gap:29px;list-style:none;height:54px}
nav li>a{display:block;margin-top:17px;padding-bottom:6px;font-size:12.8px;font-weight:500;border-bottom:2px solid transparent}
nav li:hover>a,nav a[aria-current]{color:var(--o);border-color:var(--o)}
header.compact nav{display:none}
.mega{display:none;position:absolute;left:0;right:0;top:107px;background:#fffffff2;backdrop-filter:blur(14px);padding:36px 43px 40px;gap:60px;box-shadow:0 20px 40px #0002}
nav li:hover .mega,nav li:focus-within .mega{display:flex}
.side{display:grid;gap:13px;justify-items:end;align-content:start;min-width:160px;font-size:12.8px}
.side .all{font-size:17px;margin-bottom:8px}
.side a:hover{color:var(--o)}
.tiles{display:flex;gap:40px;text-align:center;font-size:12px}
.tiles img{width:150px;height:95px;object-fit:cover;border-radius:12px;margin-bottom:14px}
main{padding-top:107px}
section{scroll-margin-top:75px}
.hero{position:relative;height:min(56.25vw,calc(100vh - 107px));min-height:440px;background:#000}
.slide{position:absolute;inset:0;background-image:linear-gradient(#0000 40%,#000b),var(--art);background-size:cover;background-position:center bottom;opacity:0;transition:opacity 1.2s;display:flex;align-items:flex-end;justify-content:center;padding:0 20px 40px}
.slide.on{opacity:1}
.slide p,.lead h1,.lead p{color:#fff;text-align:center}
.slide p{font-size:clamp(24px,2.9vw,40px);font-weight:400}
.lead{height:70vh;min-height:380px;background-size:cover;background-position:center bottom;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;padding:0 20px 56px}
.lead h1{font-size:clamp(32px,4vw,54px)}
.stack{margin:20px var(--side) 40px;border-radius:var(--r);overflow:hidden}
.banner{aspect-ratio:16/9;width:100%;min-height:420px;background-size:cover;background-position:center bottom;display:flex;flex-direction:column;align-items:center;text-align:center;padding:4.5vw 24px;color:#fff}
.banner h2{font-size:clamp(28px,3.4vw,46px)}
.banner p{margin:12px 0 24px;font-size:clamp(15px,1.4vw,19px)}
.btn{display:inline-block;background:var(--o);color:#fff;border:1px solid var(--o);border-radius:10px;padding:10px 28px;font-size:12.8px;font-weight:600}
.btn.line{background:transparent;color:var(--o)}
.btn.line:hover{background:var(--o);color:#fff}
.areas{position:relative;height:calc(100vh - 53px);min-height:520px;background:linear-gradient(90deg,#000a,#0000 70%),var(--bg) center/cover;color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:56px var(--side)}
.areatext{display:grid;justify-items:start;gap:8px;font-size:17px}
.areatext h2{font-size:clamp(28px,2.9vw,40px);margin-bottom:90px}
.tabs{display:grid;grid-template-columns:repeat(5,1fr);background:#ffffff59;backdrop-filter:blur(12px);border-radius:12px;overflow:hidden}
.tabs button{background:none;border:0;color:#fff;height:92px;font-size:12.8px;font-weight:500}
.tabs button.on{background:#fff;color:#222}
.title{text-align:center;font-size:clamp(26px,2.7vw,37px);margin-bottom:56px}
.stories{padding:70px 0}
.split{display:grid;grid-template-columns:1fr 1fr;gap:4vw;align-items:center;padding-left:var(--side)}
.item{border-left:3px solid #eee;padding:14px 0 14px 34px;position:relative}
.item.on::before{content:"";position:absolute;left:-3px;top:0;width:3px;background:var(--o);height:0;animation:fill 6s linear forwards}
@keyframes fill{to{height:100%}}
.item>button{display:flex;justify-content:space-between;width:100%;background:none;border:0;font-size:16px;font-weight:500;text-align:left}
.item i::after{content:"+";font-style:normal;color:var(--o);font-size:20px}
.item.on i::after{content:"\\2212"}
.body{display:none}
.item.on .body{display:block}
.body h3{font-size:clamp(19px,2vw,27px);margin:20px 0 26px}
.shot{width:100%;height:470px;object-fit:cover}
.commit{background:#f2f2f2;padding:56px var(--side)}
.commit+.commit{padding-top:0}
.rail{display:flex;gap:22px;overflow-x:auto;scrollbar-width:none}
.tile{flex:0 0 36.5%;height:385px;border-radius:var(--r);background-size:cover;background-position:center;color:#fff;padding:40px 36px}
.tile h3{font-size:clamp(18px,1.9vw,26px);margin-bottom:22px}
.pin.rail-pin{height:220vh}
.pin.slides-pin{height:300vh}
.stick{position:sticky;top:53px;height:calc(100vh - 53px);display:flex;flex-direction:column;justify-content:center}
.slides-pin .stick{display:grid;align-content:center}
.slides-pin .row{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .6s,visibility .6s}
.slides-pin .row.on{opacity:1;visibility:visible}
.intro{text-align:center;padding:30px var(--side) 80px}
.intro h2{color:var(--o);font-size:clamp(26px,2.7vw,37px)}
.intro>i{display:block;width:1px;height:90px;background:var(--o);margin:30px auto 60px}
.intro p{max-width:980px;margin:0 auto 60px;font-size:clamp(17px,1.8vw,24px);line-height:1.7}
.intro p span{transition:opacity .3s}
.figures{display:flex;justify-content:center;gap:7vw;flex-wrap:wrap}
.figures b{display:block;font-size:clamp(34px,3.6vw,50px);font-weight:400;border-top:3px solid var(--o);padding-top:14px}
.figures span{font-size:12.8px}
.row{display:grid;grid-template-columns:1fr 1fr;align-items:center;margin:24px var(--side);background:#f2f2f2;border-radius:var(--r);overflow:hidden;min-height:480px}
.row.flush{margin:0;background:#fff}
.row>div{padding:40px 6vw 40px 56px}
.row small{font-size:12.8px;display:block}
.row small::after{content:"";display:block;width:26px;height:3px;background:var(--o);margin:14px 0 24px}
.row h2{font-size:clamp(26px,2.9vw,40px);margin-bottom:28px}
.row p{margin:-10px 0 28px}
.row img{width:100%;height:100%;object-fit:cover}
.news{display:grid;grid-template-columns:2fr 1fr 1fr;gap:16px}
.card{background:#fff;border-radius:20px;overflow:hidden;color:#111}
.card.big{grid-row:span 2}
.card img{width:100%;height:155px;object-fit:cover}
.card.big img{height:380px}
.card div{padding:18px 22px 24px}
.card span{color:var(--o);font-size:14px;font-weight:500}
.card h3{font-size:15px;margin-top:8px}
.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.posts .card img{height:200px}
.posts p{font-size:13px;margin-top:10px;color:var(--g)}
.posts[hidden]{display:none}
#post{padding-top:0;padding-bottom:0}
#post img{width:100%;border-radius:20px;margin-bottom:24px}
#post small,#post .back{display:block;margin-bottom:12px}
#post .back{color:var(--o);font-weight:600}
.prose{max-width:760px;margin:0 auto;padding:70px 24px}
.prose h1,.prose h2,.prose p{margin-bottom:18px}
form{display:grid;gap:16px;margin:24px 0}
label{display:grid;gap:6px;font-size:13px;font-weight:600}
input,select,textarea{font:inherit;padding:12px;border:1px solid #ccc;border-radius:10px;width:100%}
form .btn{justify-self:start}
footer{background:#f2f2f2;margin:8px 6px 0;padding:44px var(--side) 36px;font-size:11.4px}
.cols{display:flex;justify-content:center;gap:65px;flex-wrap:wrap;margin-bottom:70px}
.cols h4{margin-bottom:10px;font-size:11.4px}
.cols a{display:block;padding:4px 0}
.cols a:hover{color:var(--o)}
footer .logo{display:block;border-bottom:1px solid #ccc;padding-bottom:30px;margin-bottom:18px}
.up{position:fixed;right:24px;bottom:24px;z-index:15;width:43px;height:43px;border-radius:50%;background:#fff;color:var(--o);font-size:22px;display:grid;place-items:center;box-shadow:0 6px 18px #0003}
@media(max-width:760px){
:root{--side:14px;--r:18px}
.menu{display:block}.lang{display:none}.enquire{right:14px}.logo{font-size:17px}
nav,header.compact nav{display:none}
header.open nav{display:block;max-height:calc(100vh - 53px);overflow:auto;background:#fff}
nav ul{flex-direction:column;gap:0;height:auto;padding:0 20px 20px}
nav li>a{display:inline-block;margin-top:14px;font-size:15px}
.mega{display:block;position:static;box-shadow:none;padding:6px 0 0 14px;background:none}
.side{justify-items:start;gap:8px}.side .all,.tiles{display:none}
main{padding-top:53px}
.hero{height:calc(100vh - 53px)}
.banner{aspect-ratio:auto;height:440px;padding-top:36px}
.pin.rail-pin,.pin.slides-pin{height:auto}
.stick{position:static;height:auto}
.slides-pin .stick{display:block}
.slides-pin .row{opacity:1;visibility:visible;margin-bottom:16px}
.areatext h2{margin-bottom:30px}
.tabs{grid-template-columns:1fr 1fr}
.tabs button{height:52px}
.split,.row,.news,.posts{grid-template-columns:1fr}
.split{padding:0 14px}
.shot{height:240px}
.tile{flex-basis:82%;height:300px;padding:28px 24px}
.row{min-height:0}.row>div{padding:30px 24px}.row img{height:240px}
.card.big{grid-row:auto}.card.big img{height:200px}
.slide{background-size:100% 100%,auto 62%;background-repeat:no-repeat;background-color:var(--sky)}
}
""", encoding="utf-8")

(OUT / "main.js").write_text("""const $ = s => document.querySelectorAll(s);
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
  link.textContent = b.textContent + ' \\u203a';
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
  const body = `Name: ${d.get('name')}\\nPhone: ${d.get('phone')}\\n\\n${d.get('message')}`;
  location.href = `mailto:info@bournebess.com?subject=${encodeURIComponent('Enquiry: ' + d.get('topic'))}&body=${encodeURIComponent(body)}`;
});
""", encoding="utf-8")
print(sorted(p.name for p in OUT.rglob("*")))
