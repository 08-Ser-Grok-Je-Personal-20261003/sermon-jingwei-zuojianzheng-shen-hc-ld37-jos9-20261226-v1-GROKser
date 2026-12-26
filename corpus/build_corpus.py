# Build LD37 verbatim corpus from ccifellowship.org HTML pages (fetched 2026-12-26)
import json, re, copy, os
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'raw')
B = 'https://ccifellowship.org/books/book-of-praise/'

def soup(f):
    s = BeautifulSoup(open(os.path.join(R, f), encoding='utf8').read(), 'lxml')
    m = s.select_one('main')
    return m.select_one('#block-tulip-content') or m

def sup(el):
    el = copy.copy(el)
    for x in el.select('sup'):
        x.replace_with('^' + x.get_text())
    return el

def page_title(f):
    return re.search(r'<title>(.*?) \|', open(os.path.join(R, f), encoding='utf8').read()).group(1).strip()

corpus = {}

hc_pages = {
    1: ('confessions_heidelberg-catechism_lord-day-1.html', [1, 2]),
    12: ('confessions_heidelberg-catechism_section2_part1_lord-day-12.html', [31, 32]),
    34: ('confessions_heidelberg-catechism_section3_part1_lord-day-34.html', [92, 94]),
    36: ('confessions_heidelberg-catechism_section3_part1_lord-day-36.html', [99, 100]),
    37: ('confessions_heidelberg-catechism_section3_part1_lord-day-37.html', [101, 102]),
    43: ('confessions_heidelberg-catechism_section3_part1_lord-day-43.html', [112]),
    47: ('confessions_heidelberg-catechism_section3_part2_lord-day-47.html', [122]),
}

for ld, (f, qs) in hc_pages.items():
    c = soup(f)
    for art in c.find_all('article'):
        h4 = art.find('h4')
        if not h4 or art.find('article') is not None:
            continue
        qh = h4.get_text().strip()
        m = re.match(r'(\d+)．', qh)
        if not m:
            continue
        q = int(m.group(1))
        if q not in qs:
            continue
        ps = [sup(p).get_text().strip() for p in art.find_all('p')]
        refs = [li.get_text().strip() for li in art.select('ol.reference-list li')]
        corpus[f'HC-{q}'] = dict(
            kind='hc', q=q, ld=ld,
            question=qh, answer='\n\n'.join(ps),
            refs=refs, url=B + f[:-5].replace('_', '/')
        )

for n in [1, 2, 10, 13, 21, 25, 26, 27, 29, 34, 36]:
    f = f'confessions_the-belgic-confession_{n}.html'
    c = soup(f)
    art = c.select_one('article.article-body') or c
    ps = [sup(p).get_text().strip() for p in art.find_all('p') if not p.find_parent('ol', class_='reference-list')]
    refs = [li.get_text().strip() for li in art.select('ol.reference-list li')]
    corpus[f'BC-{n}'] = dict(
        kind='bc', number=n, title=page_title(f),
        paragraphs=ps, refs=refs,
        url=B + f'confessions/the-belgic-confession/{n}'
    )

dort_items = [
    ('DORT-1-7', 'section1', 7, '第一项教义'),
    ('DORT-1-14', 'section1', 14, '第一项教义'),
    ('DORT-2-2', 'section2', 2, '第二项教义'),
    ('DORT-2-8', 'section2', 8, '第二项教义'),
    ('DORT-5-6', 'section5', 6, '第五项教义'),
    ('DORT-5-15', 'section5', 15, '第五项教义'),
]
for k, sec, n, lab in dort_items:
    f = f'confessions_canons-of-dort_{sec}_{n}.html'
    c = soup(f)
    art = c.select_one('article.article-body') or c
    ps = [sup(p).get_text().strip() for p in art.find_all('p') if not p.find_parent('ol', class_='reference-list')]
    refs = [li.get_text().strip() for li in art.select('ol.reference-list li')]
    corpus[k] = dict(
        kind='dort', head=lab, number=n, title=page_title(f),
        paragraphs=ps, refs=refs,
        url=B + f'confessions/canons-of-dort/{sec}/{n}'
    )

for k, slug, cname in [
    ('CREED-apostles', 'apostles-creed', '使徒信经·清读全文'),
    ('CREED-nicene', 'nicene-creed', '尼西亚信经·清读全文'),
    ('CREED-athanasian', 'athanasian-creed', '亚他那修信经·清读全文'),
]:
    c = soup(f'creeds_{slug}.html')
    box = c.select_one('.alert')
    corpus[k] = dict(
        kind='creed', title=cname,
        text='\n\n'.join(x.get_text().strip() for x in box.find_all('p')).rstrip(),
        url=B + 'creeds/' + slug
    )

with open(os.path.join(HERE, 'ld37-corpus.json'), 'w', encoding='utf8') as out:
    json.dump(corpus, out, ensure_ascii=False, indent=1)

labels = {
    'HC-1': '海德堡第1问（唯一的安慰｜属于基督）',
    'HC-2': '海德堡第2问（三件事｜罪—救赎—感恩）',
    'HC-31': '海德堡第31问（为什么称他为基督）',
    'HC-32': '海德堡第32问（为什么你被称为基督徒｜宣告他的名）',
    'HC-92': '海德堡第92问（什么是神的律法｜十诫全文，含第三诫与第九诫）',
    'HC-94': '海德堡第94问（第一条诫命｜单单敬畏与信靠独一真神）',
    'HC-99': '海德堡第99问（第三条诫命的吩咐｜主日36衔接）',
    'HC-100': '海德堡第100问（亵渎神名之罪的严重性｜主日36衔接）',
    'HC-101': '海德堡第101问（可否奉神的名敬虔地起誓｜本主日核心）',
    'HC-102': '海德堡第102问（可否指着圣徒或其他受造物起誓｜本主日核心）',
    'HC-112': '海德堡第112问（第九条诫命｜诚实作见证与维护真理）',
    'HC-122': '海德堡第122问（主祷文第一个祈求｜愿人都尊你的名为圣）',
}

md_lines = [
    '# 主日37原文引证语料库（ccifellowship.org 逐字原文）',
    '',
    '来源：https://ccifellowship.org（抓取与核验日期：2026-12-26）',
    f'条目总数：{len(corpus)} 条（海德堡要理问答 12 问、比利时信条 11 条、多特信经 6 条、三大普世信经 3 篇）。',
    '',
]
for k, v in corpus.items():
    if v['kind'] == 'hc':
        lab = labels.get(k, f"海德堡第{v['q']}问")
        body = v['question'] + '\n\n' + v['answer']
    elif v['kind'] == 'creed':
        lab = v['title']
        body = v['text']
    else:
        lab = v['title']
        body = v['title'] + '\n\n' + '\n\n'.join(v['paragraphs'])
    md_lines.append(f'## {k}｜{lab}')
    md_lines.append(f"来源：{v['url']}")
    md_lines.append('')
    md_lines.append('```text')
    md_lines.append(body)
    md_lines.append('```')
    if v.get('refs'):
        md_lines.append('')
        md_lines.append('经文附注：' + '；'.join(v['refs']))
    md_lines.append('')

with open(os.path.join(HERE, 'ld37-corpus.md'), 'w', encoding='utf8') as out:
    out.write('\n'.join(md_lines))

print(f'Built {len(corpus)} corpus items successfully.')
for k in ['HC-101', 'HC-102', 'HC-112', 'BC-13', 'BC-36', 'DORT-2-2', 'DORT-2-8']:
    v = corpus[k]
    print(f'\n--- {k} ---')
    if v['kind'] == 'hc':
        print(v['question'])
        print(v['answer'])
        print('Refs:', v['refs'])
    else:
        print(v['title'])
        print('\n'.join(v['paragraphs']))
