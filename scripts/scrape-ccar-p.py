#!/usr/bin/env python3
"""Scrape the CCAR-P Concept Check and Build Coach prompts from aicertguides.com.

Layout written under ccar-p/:
  {d}-{Section-Title}/{n}-{Task-Title}.md                 concept check
  {d}-{Section-Title}/build-coach/{n}-{Task-Title}.md     build coach
d and n are the lesson numbers the site displays (the URL numbers differ).
"""
import html, json, os, re, sys, time, urllib.request

BASE = 'https://aicertguides.com'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ccar-p')


def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    time.sleep(0.5)
    return urllib.request.urlopen(req, timeout=60).read().decode()


def flight(page):
    parts = re.findall(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', page, flags=re.S)
    return ''.join(json.loads(p) for p in parts)


def prompt(f, key):
    m = re.search(r'"%s":\{"label":"[^"]*","description":"(?:[^"\\]|\\.)*","prompt":"([^"]*)"\}' % key, f)
    ref = m.group(1)
    if not ref.startswith('$'):
        return ref
    h = re.search(r'(?<![0-9A-Za-z])' + re.escape(ref[1:]) + r':T([0-9a-f]+),', f)
    return f[h.end():].encode()[:int(h.group(1), 16)].decode()


def slug(t):
    return t.replace(',', '').replace('vs.', 'vs').replace(' ', '-')


def page_title(page):
    return html.unescape(re.search(r'<title>(.*?)</title>', page).group(1))


def main():
    top = get('/ccar-p/learn')
    count = 0
    for dom in sorted(set(re.findall(r'/ccar-p/learn/\d+-[a-z0-9-]+', top))):
        dpage = get(dom)
        dn = re.search(r'learn/(\d+)-', dom).group(1)
        dtitle = page_title(dpage).split(' — ')[0]
        ddir = os.path.join(OUT, f'{dn}-{slug(dtitle)}')
        for link in sorted(set(re.findall(re.escape(dom) + r'/\d+-\d+-[a-z0-9-]+', dpage))):
            page = get(link)
            f = flight(page)
            # the page title carries the displayed lesson number; lessonId in the data is the URL number
            lesson = re.match(r'(\d+)\.(\d+) — (.*?) \| ', page_title(page))
            d, n, title = lesson.group(1), lesson.group(2), lesson.group(3)
            assert d == dn, (d, dn, link)
            name = f'{n}-{slug(title)}.md'
            for sub, key in (('', 'conceptCheck'), ('build-coach', 'buildCoach')):
                os.makedirs(os.path.join(ddir, sub), exist_ok=True)
                with open(os.path.join(ddir, sub, name), 'w') as fh:
                    fh.write(prompt(f, key))
            count += 1
            print(d, n, title, flush=True)
    print('lessons', count)


if __name__ == '__main__':
    main()
