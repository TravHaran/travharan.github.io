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
    blog = 'aria-current="page"' if path.split('/')[0] == 'blog' else ''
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
post_files = sorted((root / 'content/posts').glob('*.md'))
playlists = {
    'rangefinder': ('Ultrasonic Rangefinder', 'echo', 'Electronics',
        'Build a distance meter without a microcontroller, from the first digit to a calibrated echo.'),
    'pathlab': ('PathLab', 'pathlab', 'Motion planning',
        'Follow a robot from its first collision check to a route with room to clear obstacles.'),
}
series = {key: [f for f in post_files if f.match(f'*-{key}-*.md')] for key in playlists}
chapters = series['rangefinder']
date_note = ('The report is dated December 17, 2020. The seven dates below reconstruct the build '
             'order, one stage per day. The revised circuit has not been bench-tested.')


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
    if repo == 'pathlab':
        body += '<ol>' + ''.join(f'<li>{chapter_link(f)}</li>' for f in series['pathlab']) + '</ol>'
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

def stamp(file):
    return date.fromisoformat(file.name[:10])


def date_label(file):
    day = stamp(file)
    prefix = 'Est. ' if file in chapters else ''
    return f'<time datetime="{day}">{prefix}{day:%b %d, %Y}</time>'


def playlist_path(key):
    return 'blog/playlists/' + key


def playlist_card(key):
    name, art, category, summary = playlists[key]
    files = series[key]
    return f"""<a class="playlist" href="/{playlist_path(key)}/">
<div class="cover"><img src="/art/{art}.svg" width="400" height="220" alt="">
<span><svg aria-hidden="true" width="17" height="16" viewBox="0 0 17 16">
<path d="M1 3H16M1 8H16M1 13H10" stroke="currentColor" stroke-width="2"/></svg>
{len(files)} posts</span></div>
<div class="details"><small>{category}</small><h3>{name}</h3><p>{summary}</p>
<b>View playlist →</b></div></a>"""


def article_nav(file, key):
    files = series[key]
    i = files.index(file)
    links = [f'<a href="/{playlist_path(key)}/">View playlist · {i+1} of {len(files)}</a>']
    if i:
        links.append(chapter_link(files[i-1], '← Previous · '))
    if i+1 < len(files):
        links.append(chapter_link(files[i+1], 'Next · '))
    else:
        links.append(f'<a href="/projects/{key}/">Explore the project →</a>')
    return '<nav class="chapters" aria-label="Playlist navigation">' + ''.join(links) + '</nav>'


posts = {}
archive = []
summaries = {}
year = None
for file in post_files:
    (name, topic, summary), body = read(file)
    summaries[file] = summary
    path = post_path(file)
    key = next((k for k, files in series.items() if file in files), None)
    back = '<a href="/blog/">← Blog</a>'
    if key:
        files = series[key]
        n = files.index(file) + 1
        back = f'<a href="/{playlist_path(key)}/">← Playlist · Part {n} of {len(files)}</a>'
        if file == chapters[0]:
            body = body.replace('<!--bench-->', (root/'bench.html').read_text(encoding='utf8'))
        body += article_nav(file, key)
    meta = f'<small>{date_label(file)} · {topic}</small>'
    posts[file] = f"""<a class="entry" href="/{path}/">{meta}
<h3>{name} <span>→</span></h3><p>{summary}</p></a>"""
    if year != stamp(file).year:
        year = stamp(file).year
        archive.append(f'<h3 class="year">{year}</h3>')
    archive.append(f"""<a class="post-row" href="/{path}/">{date_label(file)}
<span>{name}</span><b aria-hidden="true">→</b></a>""")
    page(path, name, summary, f"""<article>
{back}<h1>{name}</h1>{meta}{body}</article>""")


for key, (name, art, category, summary) in playlists.items():
    files = series[key]
    rows = ''.join(f"""<li><a href="/{post_path(f)}/">
<span class="number">{n:02}</span><div>{date_label(f)}
<h3>{escape(f.read_text(encoding='utf8').splitlines()[0].split(' — ')[-1])}</h3>
<p>{summaries[f]}</p></div><b aria-hidden="true">→</b></a></li>"""
                   for n, f in enumerate(files, 1))
    note = f'<p class="date-note">{date_note}</p>' if key == 'rangefinder' else ''
    page(playlist_path(key), name+' playlist', summary, f"""
<section class="wrap collection"><a href="/blog/">← Blog</a>
<div class="collection-head"><div><small>{category} · {len(files)} posts</small>
<h1>{name}</h1><p>{summary}</p>
<a class="button" href="/{post_path(files[0])}/">Start with part 1 →</a></div>
<img src="/art/{art}.svg" width="400" height="220" alt=""></div>
<h2>Reading order</h2>{note}<ol class="chapters-list">{rows}</ol></section>""")


latest = sorted(post_files, key=stamp, reverse=True)[:3]
page('blog', 'Blog', 'Engineering notes on robotics, geometry and software.', f"""
<section class="wrap blog"><h1>Blog<span>.</span></h1>
<p>Notes from my work in electronics, robotics and computer science.</p>
<section aria-labelledby="playlists"><div class="heading"><h2 id="playlists">Reading playlists<span>.</span></h2>
<a class="jump" href="/blog/#all-posts">All {len(posts)} posts ↓</a></div>
<p>Choose a project to follow it step by step, or jump to any chapter.</p>
<div class="playlists">{''.join(playlist_card(key) for key in playlists)}</div></section>
<section aria-labelledby="all-posts"><div class="heading"><h2 id="all-posts">All posts<span>.</span></h2>
<small>Oldest first</small></div>
<p class="date-note">Dates follow the project work. The rangefinder dates are estimates based on the December 17, 2020 report.</p>
{''.join(archive)}</section></section>""")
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
<section class="wrap block"><div class="heading"><h2>From the blog<span>.</span></h2><a href="/blog/">All posts →</a></div>{''.join(posts[f] for f in latest)}</section>
<section class="wrap block about" id="about">
<img src="/Images/profile.png" width="190" height="190" loading="lazy" alt="Travis Ratnaharan">
<div><h2>About me<span>.</span></h2>
<p>I hold a B.Eng. in Engineering Physics from McMaster University. I’m pursuing a Bachelor of Computer Science at the University of Windsor and expect to graduate in 2027.</p>
<p>I enjoy tackling challenging engineering problems, especially those that bring together physics, mathematics and computer science.</p>
<p><a href="{email}">Get in touch ↗</a></p></div></section>""")
