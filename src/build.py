#!/usr/bin/env python3
"""Builds the one-page site. Usage: python3 build.py <folder with the three repos> <output.html>
The instruction sheets come straight from the README and guide files of each program,
except claude-desktop.md in this folder."""
import re, sys, html, pathlib, textwrap, markdown
repos, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
here = pathlib.Path(__file__).parent
GH = 'https://github.com/lindenaaron1/'
read = lambda r, f: (repos / r / f).read_text(encoding='utf-8')
dl = lambda r, f: f'{GH}{r}/releases/latest/download/{f}'

def section(r, title):
    m = re.search(r'^## ' + re.escape(title) + r'\n(.*?)(?=^## |\Z)', read(r, 'README.md'), re.S | re.M)
    return m[1].strip()

def install(r, which):
    """The Install chapter of a README, for one kind of computer."""
    s = section(r, 'Install')
    name = {'erisa-suite': 'ERISA-Suite', 'sales-suite': 'Sales-Suite'}[r]
    need = s.split('\n\n')[0]
    size = re.search(r'^The download is about.*$', s, re.M)[0]
    warn = re.search(r'^The files are not signed.*$', s, re.M)[0]
    win = re.search(r'\*\*Windows\*\*\n(.*?)(?=\n\*\*Mac\*\*\n)', s, re.S)[1].strip()
    mac = re.search(r'\n\*\*Mac\*\*\n(.*?)(?=\n\nTo be sure)', s, re.S)[1].strip()
    sure = re.search(r'^To be sure that.*$', s, re.M)[0]
    both = 'Windows 10 or 11 (64-bit) or a Mac with macOS 13.5 or newer'
    assert both in need, 'the sentence on what you need has changed'
    need = need.replace(both, 'Windows 10 or 11 (64-bit)' if which == 'windows' else 'a Mac with macOS 13.5 or newer')
    if which == 'windows':
        get = f'[Download for Windows]({dl(r, name + "-Setup.exe")})'
        return '\n\n'.join([get, need, warn, win, size, sure])
    get = f'[Download for a Mac with M1 or newer]({dl(r, name + "-mac-arm64.dmg")})\n\n[Download for a Mac with Intel]({dl(r, name + "-mac-x64.dmg")})'
    which_mac = '**Which Mac do you have?** Open the Apple menu and choose **About This Mac**. If it says **Chip**, take the first file. If it says **Processor** and Intel, take the second.'
    return '\n\n'.join([get, which_mac, need, warn, mac, size, sure])

def guide(r, f):
    s = read(r, f)
    return re.sub(r'\A# .*\n', '', s).strip()

E, S, A = 'erisa-suite', 'sales-suite', 'archive-suite'
# id, program, link text, page title, markdown
G = [
 ('erisa-windows', E, 'Install on Windows', 'Install ERISA Suite on Windows', install(E, 'windows')),
 ('erisa-mac', E, 'Install on a Mac', 'Install ERISA Suite on a Mac', install(E, 'mac')),
 ('erisa-start', E, 'First start', 'ERISA Suite: the first start', section(E, 'First start') + "\n\n## Tiingo's plans\n\n" + section(E, "Tiingo's plans")),
 ('erisa-care', E, 'Update, back up, remove', 'ERISA Suite: update, back up, remove', section(E, 'Update, back up, remove') + '\n\n## Your data\n\n' + section(E, 'Your data')),
 ('erisa-limits', E, "What it doesn't do", "What ERISA Suite doesn't do", section(E, "What it doesn't do")),
 ('erisa-aws', E, 'Run it on AWS', 'Run ERISA Suite on AWS', guide(E, 'AWS-GUIDE.md')),
 ('sales-windows', S, 'Install on Windows', 'Install Sales Suite on Windows', install(S, 'windows')),
 ('sales-mac', S, 'Install on a Mac', 'Install Sales Suite on a Mac', install(S, 'mac')),
 ('sales-start', S, 'First steps', 'Sales Suite: first steps', section(S, 'First steps')),
 ('sales-ai', S, 'Build it with your own AI', 'Build your own CRM by talking', guide(S, 'AI-GUIDE.md')),
 ('sales-claude', S, 'About Claude Desktop connection', 'About Claude Desktop connection', (here / 'claude-desktop.md').read_text(encoding='utf-8')),
 ('sales-office', S, 'Use it as a team in one office', 'Sales Suite for a team, in one office', guide(S, 'TEAM-GUIDE-OFFICE.md')),
 ('sales-team-aws', S, 'Use it as a team on AWS', 'Sales Suite for a team, on AWS', guide(S, 'TEAM-GUIDE-AWS.md')),
 ('sales-aws', S, 'Run it on AWS for yourself', 'Run Sales Suite on AWS', guide(S, 'AWS-GUIDE.md')),
 ('sales-care', S, 'Update, back up, remove', 'Sales Suite: update, back up, remove', section(S, 'Update, back up, remove') + '\n\n## Your data\n\n' + section(S, 'Your data')),
 ('sales-limits', S, "What it doesn't do", "What Sales Suite doesn't do", section(S, "What it doesn't do")),
 ('archive-aws', A, 'Set it up in AWS', 'Set up Archive Suite in your AWS account', guide(A, 'AWS-GUIDE.md')),
 ('archive-android', A, 'Texts on Android phones', "Archive the texts of your firm's Android phones", guide(A, 'ANDROID-GUIDE.md')),
 ('archive-iphone', A, 'iPhone messages', 'Archive iPhone messages', guide(A, 'IPHONE-GUIDE.md')),
 ('archive-browser', A, 'Pages behind a sign-in', 'The browser button', guide(A, 'EXTENSION-GUIDE.md')),
 ('archive-mail', A, 'Copies by e-mail', 'Copies by e-mail, and files by SFTP', guide(A, 'MAIL-GUIDE.md')),
 ('archive-lock', A, 'Lock records for 7 years', 'Lock the records', section(A, 'Lock the records')),
 ('archive-cost', A, 'What it costs', 'What Archive Suite costs', section(A, 'What it costs')),
 ('archive-care', A, 'Update, back up, remove', 'Archive Suite: update, back up, remove', section(A, 'Update, back up, remove') + '\n\n## Your data\n\n' + section(A, 'Your data')),
 ('archive-limits', A, "What it doesn't do", "What Archive Suite doesn't do", section(A, "What it doesn't do") + '\n\n## What was tested\n\n' + section(A, 'What was tested')),
 ('archive-privacy', A, 'Android app privacy', 'Privacy policy of the Android app', guide(A, 'ANDROID-PRIVACY.md')),
]
LOCAL = {(E,'AWS-GUIDE.md'):'erisa-aws',(S,'AI-GUIDE.md'):'sales-ai',(S,'AWS-GUIDE.md'):'sales-aws',(S,'TEAM-GUIDE-OFFICE.md'):'sales-office',
 (S,'TEAM-GUIDE-AWS.md'):'sales-team-aws',(A,'AWS-GUIDE.md'):'archive-aws',(A,'ANDROID-GUIDE.md'):'archive-android',(A,'IPHONE-GUIDE.md'):'archive-iphone',
 (A,'EXTENSION-GUIDE.md'):'archive-browser',(A,'MAIL-GUIDE.md'):'archive-mail',(A,'ANDROID-PRIVACY.md'):'archive-privacy',
 (A,'#lock-the-records'):'archive-lock',(A,'README.md#lock-the-records'):'archive-lock',(A,'#update-back-up-remove'):'archive-care',
 (A,'README.md#update-back-up-remove'):'archive-care',(A,'README.md#what-it-costs'):'archive-cost',(A,'README.md#install'):'archive-aws',
 (S,'README.md#install'):'sales-windows',(E,'README.md#install'):'erisa-windows'}
FILES = {A: ['archive-suite.apk','archive-suite-helper-mac.sh','Archive-Suite-Helper-Setup.exe','archive-suite-extension.zip']}

def render(r, md):
    def link(m):
        u = m[1]
        if re.match(r'https?:|mailto:', u): return m[0]
        if (r, u) in LOCAL: return f'](#{LOCAL[r, u]})'
        if u.startswith('#'): raise SystemExit(f'unknown place {u} in {r}')
        return f']({GH}{r}/blob/main/{u})'
    md = re.sub(r'\]\(([^)\s]+)\)', link, md)
    for f in FILES.get(r, []):   # the first mention of a file becomes its download
        md = re.sub(r'(?<!\[)`' + re.escape(f) + '`', f'[`{f}`]({dl(r, f)})', md, count=1)
    # GitHub starts a list right under a line of text; this converter wants an empty line
    md = re.sub(r'^(?!\s*(?:\d+\.|[-*>|#])\s?)(\S.*)\n(?=(?:1\.|-) )', r'\1\n\n', md, flags=re.M)
    blocks = []   # a code block inside a numbered step
    def keep(m):
        blocks.append(html.escape(textwrap.dedent(m[2]).strip('\n')))
        return f'{m[1]}CODEBLOCK{len(blocks) - 1}X\n'
    md = re.sub(r'^([ ]+)```\w*\n(.*?)^[ ]+```[ ]*\n?', keep, md, flags=re.S | re.M)
    h = markdown.markdown(md, extensions=['tables', 'fenced_code', 'sane_lists'], tab_length=2)
    h = re.sub(r'<p>CODEBLOCK(\d+)X</p>', lambda m: f'<pre><code>{blocks[int(m[1])]}</code></pre>', h)
    assert 'CODEBLOCK' not in h, h[max(0, h.find('CODEBLOCK') - 200):][:300]
    h = h.replace('<table>', '<div class=scroll><table>').replace('</table>', '</table></div>')
    h = re.sub(r'<pre>', '<pre tabindex=0>', h)
    return re.sub(r'<a href="(https?:[^"]+)"', r'<a href="\1" target=_blank rel=noopener', h)

def links(r):
    return '\n'.join(f'<li><a href="#{i}">{html.escape(t)}</a>' for i, p, t, _, _ in G if p == r)

arts = '\n'.join(f'<article class=guide id="g-{i}" data-name="{html.escape(t)}" data-prog="{p}" hidden>\n<h1 tabindex=-1>{html.escape(h)}</h1>\n{render(p, m)}\n</article>' for i, p, t, h, m in G)
page = (here / 'page.html').read_text(encoding='utf-8')
for k, v in {'ERISA_LINKS': links(E), 'SALES_LINKS': links(S), 'ARCHIVE_LINKS': links(A), 'GUIDES': arts}.items():
    page = page.replace('{{' + k + '}}', v)
assert '{{' not in page
out.write_text(page, encoding='utf-8')
print(len(G), 'instruction sheets,', len(page) // 1024, 'KB')
