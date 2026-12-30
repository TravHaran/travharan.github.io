"""Generate the public GitHub Pages site from Markdown using Pandoc."""
from datetime import date
from html import escape
import re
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


# Use one ordered list for the project page, chapter links and blog index.
chapters = sorted((root / 'content/posts').glob('*-rangefinder-*.md'))


def post_path(file):
    return 'blog/' + re.sub(r'^\d{2}-', '', file.stem[11:])


def chapter_link(file, label=''):
    title = file.read_text(encoding='utf8').splitlines()[0].split(' — ')[-1]
    return f'<a href="/{post_path(file)}/">{label}{escape(title)}</a>'


def build_guide():
    items = ''.join(f'<li>{chapter_link(f)}</li>' for f in chapters)
    return f'<section id="guide"><h2>Build the rangefinder</h2><p>Seven bench sessions, from a pair of digits to a timed echo. The revised 5 V circuit is a design for testing, based on my 2020 prototype.</p><ol>{items}</ol></section>'


cards = []
for file in sorted((root / 'content/projects').glob('*.md')):
    (name, topic, stack, repo, art, summary), body = read(file)
    path = 'projects/' + file.stem.split('-', 1)[1]
    if repo == 'Ultrasonic-RangeFinder':
        intro, rest = body.split('</p>', 1)
        body = intro + '</p>' + build_guide() + rest
    cards.append(f"""<a class="card" href="/{path}/">
<img loading="lazy" src="/{art}" width="400" height="220" alt="">
<div><small>{topic}</small><h3>{name} <span>↗</span></h3>
<p>{summary}</p><div class="stack">{stack}</div></div></a>""")
    page(path, name, summary, f"""<article>
<a href="/#projects">← All projects</a>
<h1>{name}</h1><small>{stack}</small>
<p><a class="button" href="{github}/{repo}">View on GitHub ↗</a></p>
{body}</article>""")

posts = []
# Group posts by date, keeping the reading order of same-day series.
post_files = sorted((root / 'content/posts').glob('*.md'))
for file in sorted(post_files, key=lambda f: f.name[:10], reverse=True):
    (name, topic, summary), body = read(file)
    stamp = date.fromisoformat(file.stem[:10])
    path = post_path(file)
    if file in chapters:
        i = chapters.index(file)
        if i == 0:
            body = body.replace('<!--bench-->', (root/'bench.html').read_text(encoding='utf8'))
        nav = ['<a href="/projects/rangefinder/#guide">All seven parts</a>']
        if i:
            nav.append(chapter_link(chapters[i-1], '← Previous · '))
        if i+1 < len(chapters):
            nav.append(chapter_link(chapters[i+1], 'Next · '))
        body += '<nav class="chapters" aria-label="Build guide">' + ''.join(nav) + '</nav>'
    meta = f'<small><time datetime="{stamp}">{stamp:%b %d, %Y}</time> · {topic}</small>'
    posts.append(f"""<a class="entry" href="/{path}/">{meta}
<h3>{name} <span>→</span></h3><p>{summary}</p></a>""")
    page(path, name, summary, f"""<article>
<a href="/blog/">← Blog</a><h1>{name}</h1>{meta}{body}</article>""")

page('blog', 'Blog', 'Engineering notes on robotics, geometry and software.', f"""
<section class="wrap blog"><h1>Blog<span>.</span></h1>
<p>Engineering and computer science notes, dated by when I worked on each topic.</p>
<a class="series" href="/projects/pathlab/#theory">Read the PathLab series in order →</a>
<a class="series" href="/projects/rangefinder/#guide">Build the ultrasonic rangefinder →</a>
{''.join(posts)}</section>""")
page('', 'Robotics & Software', 'Travis Ratnaharan’s projects in robotics, computational geometry and software engineering.', f"""
<section class="hero"><div class="wrap intro">
<div><small>Robotics &amp; Engineering</small>
<h1>Hi, I’m Travis<span>.</span></h1>
<p>I enjoy solving hard problems in robotics.</p>
<div class="actions"><a class="button" href="#projects">View projects ↓</a>
<a href="/blog/">Read the blog →</a></div></div>
<figure><button id="shape" type="button" aria-label="Show particle wave">
<canvas width="1280" height="860" aria-hidden="true"></canvas>
</button></figure>
</div></section>
<script defer src="/terrain.js"></script>
<section class="wrap block" id="projects">
<div class="heading"><h2>Selected projects<span>.</span></h2><a href="{github}?tab=repositories">All on GitHub ↗</a></div>
<div class="cards">{''.join(cards)}</div></section>
<section class="wrap block"><div class="heading"><h2>From the blog<span>.</span></h2><a href="/blog/">All posts →</a></div>{''.join(posts[:3])}</section>
<section class="wrap block about" id="about">
<img src="/Images/profile.png" width="190" height="190" loading="lazy" alt="Travis Ratnaharan">
<div><h2>About me<span>.</span></h2>
<p>I hold a B.Eng. in Engineering Physics from McMaster University. I’m pursuing a Bachelor of Computer Science at the University of Windsor and expect to graduate in 2027.</p>
<p>I enjoy tackling challenging engineering problems, especially those that bring together physics, mathematics and computer science.</p>
<p><a href="{email}">Get in touch ↗</a></p></div></section>""")
