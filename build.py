"""Generate the public GitHub Pages site from Markdown using Pandoc."""
from datetime import date
from html import escape
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
github = 'https://github.com/TravHaran'
email = 'mailto:travharan@gmail.com'
linkedin = 'https://www.linkedin.com/in/travis-ratnaharan/'


def page(path, title, description, body):
    output = root / path / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    blog = 'aria-current="page"' if path == 'blog' else ''
    url = 'https://travharan.github.io/' + (path + '/' if path else '')
    output.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Travis Ratnaharan</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#121214">
<link rel="canonical" href="{url}">
<link rel="icon" href="/Images/favicon-32x32.png">
<link rel="apple-touch-icon" href="/Images/apple-touch-icon.png">
<link rel="stylesheet" href="/css/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><nav class="wrap" aria-label="Main">
<a class="brand" href="/" aria-label="Travis Ratnaharan home"><img width="43" height="43" src="/Images/myLogoWhite.png" alt=""><span>Travis Ratnaharan</span></a>
<a href="/#projects">Projects</a><a href="/blog/" {blog}>Blog</a><a href="/#about">About</a>
<a class="contact" href="{email}">Contact ↗</a>
</nav></header>
<main id="main">{body}</main>
<footer class="wrap"><span>© Travis Ratnaharan</span><a href="{github}">GitHub ↗</a><a href="{linkedin}">LinkedIn ↗</a><a href="{email}">Email ↗</a></footer>
</body></html>
""".replace('↗', '<svg aria-hidden="true" class="arrow" viewBox="0 0 16 16"><path d="M3 13L13 3M3 3H13V13"/></svg>'), encoding='utf8')


def read(file):
    meta, body = file.read_text(encoding='utf8').split('\n\n', 1)
    html = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html5'],
                          input=body, text=True, capture_output=True, check=True).stdout
    return [escape(s) for s in meta.splitlines()], html


cards = []
for file in sorted((root / 'content/projects').glob('*.md')):
    (name, topic, stack, repo, art, summary), body = read(file)
    path = 'projects/' + file.stem.split('-', 1)[1]
    cards.append(f"""<a class="card" href="/{path}/">
<img src="/{art}" width="400" height="220" alt="">
<div><small>{topic}</small><h3>{name} <span>↗</span></h3>
<p>{summary}</p><div class="stack">{stack}</div></div></a>""")
    page(path, name, summary, f"""<article>
<a href="/#projects">← All projects</a>
<h1>{name}</h1><small>{stack}</small>
<p><a class="button" href="{github}/{repo}">View on GitHub ↗</a></p>
{body}</article>""")

posts = []
for file in sorted((root / 'content/posts').glob('*.md'), reverse=True):
    (name, topic, summary), body = read(file)
    stamp = date.fromisoformat(file.stem[:10])
    path = 'blog/' + file.stem[11:]
    meta = f'<small>{stamp:%b %d, %Y} · {topic}</small>'
    posts.append(f"""<a class="entry" href="/{path}/">{meta}
<h3>{name} <span>→</span></h3><p>{summary}</p></a>""")
    page(path, name, summary, f"""<article>
<a href="/blog/">← Blog</a><h1>{name}</h1>{meta}{body}</article>""")

page('blog', 'Blog', 'Engineering notes on robotics, geometry and software.', f"""
<section class="wrap blog"><h1>Blog<span>.</span></h1>
<p>Notes on engineering, computer science and what I’m building next.</p>
{''.join(posts)}</section>""")
page('', 'Robotics & Software', 'Travis Ratnaharan’s projects in robotics, computational geometry and software engineering.', f"""
<section class="hero"><div class="wrap intro">
<div><small>Robotics &amp; Software Engineering</small>
<h1>Hi, I’m Travis<span>.</span></h1>
<p>I build motion planners, robot simulators and tools for understanding code. I study computer science at the University of Windsor.</p>
<div class="actions"><a class="button" href="#projects">View projects ↓</a>
<a href="/blog/">Read the blog →</a></div></div>
<figure><canvas width="1280" height="860" role="img" aria-label="Illustration of a route over a wireframe terrain"></canvas>
<figcaption><button id="replay">↻ &nbsp;Replay route</button></figcaption></figure>
</div></section>
<script defer src="/terrain.js"></script>
<section class="wrap block" id="projects">
<div class="heading"><h2>Selected projects<span>.</span></h2><a href="{github}?tab=repositories">All on GitHub ↗</a></div>
<div class="cards">{''.join(cards)}</div></section>
<section class="wrap block"><div class="heading"><h2>From the blog<span>.</span></h2><a href="/blog/">All posts →</a></div>{''.join(posts[:2])}</section>
<section class="wrap block about" id="about">
<img src="/Images/profile.png" width="190" height="190" loading="lazy" alt="Travis Ratnaharan">
<div><h2>About me<span>.</span></h2>
<p>I’m Travis Ratnaharan. I graduated from McMaster University in Engineering Physics and expect to finish my computer science degree at Windsor in 2027.</p>
<p>At Windsor’s Mechatronics &amp; Robotics Lab, I worked on robot arm simulation and inverse kinematics. I’ve also taught C and C++ as a teaching assistant, built monitoring software at Amazon and profiled machine learning models on embedded hardware at Deeplite.</p>
<p>I’m interested in graduate research and internships in robotics and motion planning. <a href="{email}">Get in touch ↗</a></p></div></section>""")
