"""สร้างต้นแบบ 7 หน้า (และหน้าบทความภาษาอังกฤษ) บนโครง HTML ของ OJS 3.3: python3 make.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME, NAME_EN = 'วารสารจิตเวชและสุขภาพจิตเลยราชนครินทร์', 'Loei Rajanagarindra Journal of Psychiatry and Mental Health'
ISSUE = 'ปีที่ 1 ฉบับที่ 1 (2570): กรกฎาคม – กันยายน 2570'
NAV = [('issue.html', 'ฉบับปัจจุบัน'), ('about.html', 'เกี่ยวกับวารสาร'), ('board.html', 'กองบรรณาธิการ'),
       ('policy.html', 'จริยธรรมและคำแนะนำผู้เขียน')]
TO_CONFIRM = []
def d(s):   # ข้อความที่กองบรรณาธิการต้องยืนยัน รวมไว้ใน CONFIRM.md
    if s not in TO_CONFIRM: TO_CONFIRM.append(s)
    return s

ARTICLES = [('นิพนธ์ต้นฉบับ', [
  ('ผลของการติดตามเยี่ยมบ้านต่อการกินยาต่อเนื่องของผู้ป่วยจิตเภทในชุมชน (บทความตัวอย่าง)', 'ผู้นิพนธ์ ก, ผู้นิพนธ์ ข, ผู้นิพนธ์ ค', '1–12'),
  ('ปัจจัยที่เกี่ยวข้องกับภาระของผู้ดูแลผู้ป่วยจิตเวชในพื้นที่ชนบท (บทความตัวอย่าง)', 'ผู้นิพนธ์ ง, ผู้นิพนธ์ จ', '13–24'),
  ('การพัฒนาระบบส่งต่อผู้ป่วยจิตเวชที่ใช้สารเสพติดกลับสู่ชุมชน (บทความตัวอย่าง)', 'ผู้นิพนธ์ ฉ, ผู้นิพนธ์ ช, ผู้นิพนธ์ ซ', '25–37')]),
 ('บทความปริทัศน์', [
  ('บทบาทของอาสาสมัครสาธารณสุขในการดูแลสุขภาพจิตชุมชน: การทบทวนวรรณกรรม (บทความตัวอย่าง)', 'ผู้นิพนธ์ ฌ, ผู้นิพนธ์ ญ', '38–50')])]

def sidebar(lang_links=''):
    return f'''<div class="pkp_structure_sidebar left" role="complementary" aria-label="แถบด้านข้าง">
<div class="pkp_block block_make_submission"><h2 class="pkp_screen_reader">ส่งบทความ</h2><div class="content"><a class="block_make_submission_link" href="submit.html">ส่งบทความ</a></div></div>
{lang_links}
<div class="pkp_block block_custom"><h2 class="title">ข้อมูลวารสาร</h2><div class="content">
<p>ISSN XXXX-XXXX (Online)<br>ออก {d('ปีละ 4 ฉบับ')}<br>ผู้ทรงคุณวุฒิอย่างน้อย 2 คนต่อเรื่อง {d('แบบปกปิดสองทาง')}<br>{d('ไม่มีค่าธรรมเนียมการตีพิมพ์')}</p></div></div>
<div class="pkp_block block_custom"><h2 class="title">สำหรับผู้เขียน</h2><div class="content"><ul>
<li><a href="policy.html#guideline">คำแนะนำผู้เขียน</a></li><li><a href="#">แม่แบบบทความ (Word)</a></li><li><a href="#">แบบรับรองการส่งบทความ</a></li></ul></div></div>
</div>'''

# ภาพถ่ายโรงพยาบาลแบบมีมิติบนหน้าแรก ถ้า JavaScript หรือ WebGL ใช้ไม่ได้ styleSheet.css แสดงภาพนิ่งแทน
STAGE = '''<div class="jl-hero-actions"><a class="jl-hero-main" href="issue.html">อ่านฉบับปัจจุบัน</a><a href="submit.html">ส่งบทความ</a></div>
<div class="jl-stage" role="group" aria-label="ภาพถ่ายมุมสูงของโรงพยาบาลจิตเวชเลยราชนครินทร์"><div class="jl-stage-tools"><button type="button" data-turn="left" aria-label="ขยับมุมมองไปทางซ้าย">←</button><button type="button" data-time>ดูยามเย็น</button><button type="button" data-turn="right" aria-label="ขยับมุมมองไปทางขวา">→</button></div></div>'''

def page(fname, title, main, lang='th', cls='page', side=None):
    is_home = fname == 'index.html'
    nav = ''.join(f'<li><a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a></li>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>ต้นแบบ: {title} | {NAME}</title>
<link rel="stylesheet" href="assets/ojs-base.css"><link rel="stylesheet" href="styleSheet.css"><link rel="stylesheet" href="assets/proto.css"></head>
<body dir="ltr"{' class="pkp_page_index"' if is_home else ""}><div class="proto-bar" lang="th">ต้นแบบเพื่อพิจารณา ไม่ใช่เว็บไซต์ทางการ ข้อมูลในหน้าเป็นตัวอย่าง</div>
<div class="pkp_structure_page">
<header class="pkp_structure_head" id="headerNavigationContainer" lang="th">
<nav class="cmp_skip_to_content" aria-label="ลิงก์ข้าม"><a href="#pkp_content_main">ข้ามไปที่เนื้อหาหลัก</a></nav>
<div class="pkp_head_wrapper">
<div class="pkp_site_name_wrapper"><button class="pkp_site_nav_toggle" aria-expanded="false"><span>เปิดเมนู</span></button>
<div class="pkp_site_name"><a href="index.html" class="is_text">{NAME}<small lang="en">{d(NAME_EN)}</small></a></div>{STAGE if is_home else ""}</div>
<nav class="pkp_site_nav_menu" aria-label="เมนูเว็บไซต์"><div class="pkp_navigation_primary_row"><div class="pkp_navigation_primary_wrapper">
<ul id="navigationPrimary" class="pkp_navigation_primary pkp_nav_list">{nav}</ul>
<div class="pkp_navigation_search_wrapper"><a href="#" class="pkp_search pkp_search_desktop">ค้นหา</a></div></div></div>
<div class="pkp_navigation_user_wrapper" id="navigationUserWrapper"><ul id="navigationUser" class="pkp_navigation_user pkp_nav_list"><li class="profile"><a href="#">ลงทะเบียน</a></li><li class="profile"><a href="#">เข้าสู่ระบบ</a></li></ul></div></nav>
</div></header>
<div class="pkp_structure_content has_sidebar"><main class="pkp_structure_main"><a id="pkp_content_main"></a><div class="{cls}">
{main}
</div></main>{side or sidebar()}</div>
<div class="pkp_structure_footer_wrapper" lang="th"><footer class="pkp_structure_footer"><div class="pkp_footer_content"><strong>{NAME}</strong><br>โรงพยาบาลจิตเวชเลยราชนครินทร์ กรมสุขภาพจิต กระทรวงสาธารณสุข<br>{'ติดต่อกองบรรณาธิการ: [อีเมล] โทร. [หมายเลข]'}</div></footer></div>
</div><div class="proto-toast" role="status" lang="th"></div><script src="assets/proto.js"></script>{'<script src="assets/hospital-data.js"></script><script src="assets/hospital.js"></script>' if is_home else ""}</body></html>'''
    (ROOT / fname).write_text(html)

def crumbs(*items):
    li = ''.join(f'<li><a href="{h}">{t}</a> <span class="separator">/</span> </li>' for h, t in items[:-1])
    return f'<nav class="cmp_breadcrumbs" aria-label="ท่านอยู่ที่นี่"><ol>{li}<li class="current"><span aria-current="page">{items[-1]}</span></li></ol></nav>'

def toc(h):
    out = f'''<div class="obj_issue_toc"><div class="heading"><a class="cover" href="issue.html"><img src="assets/cover.svg" width="420" height="594" alt="ปกวารสาร {ISSUE}"></a>
<div class="description"><p>ฉบับปฐมฤกษ์รวมงานวิจัยและบทความวิชาการ 4 เรื่องเกี่ยวกับ{d('การดูแลสุขภาพจิตและจิตเวชในชุมชน')} ทุกเรื่องผ่านการประเมินโดยผู้ทรงคุณวุฒิ</p><p>[ชื่อ–สกุล]<br>บรรณาธิการ</p></div>
<div class="published"><span class="label">เผยแพร่แล้ว:</span> <span class="value">2027-09-15</span></div></div><div class="sections">'''
    for section, items in ARTICLES:
        out += f'<div class="section"><h{h}>{section}</h{h}><ul class="cmp_article_list articles">'
        for i, (t, a, p) in enumerate(items):
            href = 'article.html' if (section, i) == (ARTICLES[0][0], 0) else '#'
            out += f'<li><div class="obj_article_summary"><h{h+1} class="title"><a href="{href}">{t}</a></h{h+1}><div class="meta"><div class="authors">{a}</div><div class="pages">{p}</div></div><ul class="galleys_links"><li><a class="obj_galley_link pdf" href="#">PDF</a></li></ul></div></li>'
        out += '</ul></div>'
    return out + '</div></div>'

page('index.html', 'หน้าแรก', f'''<h1 class="pkp_screen_reader">{NAME}</h1>
<section class="current_issue"><h2>ฉบับปัจจุบัน</h2><div class="current_issue_title">{ISSUE}</div>{toc(3)}</section>''', cls='page_index_journal')

page('issue.html', 'ฉบับปัจจุบัน', f'''{crumbs(('index.html','หน้าแรก'), ISSUE)}<h1>{ISSUE}</h1>{toc(2)}''', cls='page page_issue')

page('about.html', 'เกี่ยวกับวารสาร', f'''{crumbs(('index.html','หน้าแรก'), 'เกี่ยวกับวารสาร')}<h1>เกี่ยวกับวารสาร</h1>
<h2 style="margin-top:0">วัตถุประสงค์และขอบเขต</h2>
<p>วารสารเผยแพร่งานวิจัยและบทความวิชาการด้าน{d('จิตเวชชุมชน การดูแลต่อเนื่อง และการดูแลผู้ป่วยจิตเวชที่ใช้สารเสพติดในพื้นที่')} สำหรับบุคลากรสุขภาพ นักวิจัย และผู้ปฏิบัติงานในชุมชน</p>
<p lang="en">{d('The journal publishes research and academic articles on community psychiatry, continuity of care, and community-based care for people with co-occurring psychiatric and substance use disorders.')}</p>
<h2>ข้อมูลการตีพิมพ์</h2>
<table class="jl-table"><tbody>
<tr><th scope="row">ประเภทบทความ</th><td>{d('นิพนธ์ต้นฉบับ บทความปริทัศน์ รายงานผู้ป่วย')} ทุกประเภทผ่านผู้ทรงคุณวุฒิ</td></tr>
<tr><th scope="row">ภาษา</th><td>ไทยและอังกฤษ บทความภาษาไทยต้องมีชื่อเรื่อง ผู้นิพนธ์ สังกัด บทคัดย่อ และคำสำคัญเป็นภาษาอังกฤษด้วย</td></tr>
<tr><th scope="row">กำหนดออก</th><td>{d('ปีละ 4 ฉบับ')}<br>ฉบับที่ 1 กรกฎาคม – กันยายน<br>ฉบับที่ 2 ตุลาคม – ธันวาคม<br>ฉบับที่ 3 มกราคม – มีนาคม<br>ฉบับที่ 4 เมษายน – มิถุนายน</td></tr>
<tr><th scope="row">ค่าธรรมเนียม</th><td>{d('ไม่เก็บค่าธรรมเนียมการส่ง การประเมิน และการตีพิมพ์')}</td></tr>
<tr><th scope="row">เจ้าของวารสาร</th><td>{d('โรงพยาบาลจิตเวชเลยราชนครินทร์ กรมสุขภาพจิต')}</td></tr>
<tr><th scope="row">ISSN</th><td>XXXX-XXXX (Online)</td></tr></tbody></table>
<h2>การประเมินบทความ</h2>
<p>ผู้ทรงคุณวุฒิอย่างน้อย 2 คนประเมินบทความทุกเรื่อง ผู้ประเมินต้องไม่อยู่สังกัดเดียวกับผู้นิพนธ์ การประเมินเป็น{d('แบบปกปิดสองทาง (double-blind)')} คือผู้ประเมินและผู้นิพนธ์ไม่ทราบชื่อกัน</p>
<ol><li>ผู้นิพนธ์ส่งบทความผ่านระบบ ThaiJO</li><li>บรรณาธิการตรวจขอบเขตและรูปแบบเบื้องต้น</li><li>ผู้ทรงคุณวุฒิประเมินและให้ความเห็น</li><li>ผู้นิพนธ์แก้ไขและส่งฉบับแก้ไขในระบบ</li><li>บรรณาธิการแจ้งผล และเผยแพร่เมื่อบทความได้รับการตอบรับ</li></ol>''')

BOARD = [('บรรณาธิการ', 1), ('รองบรรณาธิการ', 1), ('กองบรรณาธิการ', 6)]
AFF = ['โรงพยาบาลจิตเวชเลยราชนครินทร์', '[มหาวิทยาลัย ก] คณะ[…]', 'โรงพยาบาลจิตเวชเลยราชนครินทร์', '[มหาวิทยาลัย ข] คณะ[…]', '[มหาวิทยาลัย ค] คณะ[…]', '[โรงพยาบาลนอกกรมสุขภาพจิต ก]', '[โรงพยาบาลนอกกรมสุขภาพจิต ข]', 'โรงพยาบาลจิตเวชเลยราชนครินทร์']
rows, n = '', 0
for role, count in BOARD:
    rows += f'<h2>{role}</h2><table class="jl-table"><thead><tr><th scope="col">ชื่อ</th><th scope="col">สังกัดและที่อยู่</th></tr></thead><tbody>'
    for _ in range(count):
        rows += f'<tr><th scope="row">{d("[ตำแหน่งวิชาการ ชื่อ–สกุล]")}</th><td>{AFF[n]}<br>[จังหวัด]</td></tr>'; n += 1
    rows += '</tbody></table>'
external = sum(a.startswith('[') for a in AFF)
assert n == len(AFF) and external * 2 >= n, 'บรรณาธิการภายนอกต้องไม่น้อยกว่าครึ่ง'
page('board.html', 'กองบรรณาธิการ', f'{crumbs(("index.html","หน้าแรก"), "กองบรรณาธิการ")}<h1>กองบรรณาธิการ</h1><p>{d(f"ร่างนี้มี {n} คน เป็นบุคคลภายนอก {external} คน")}</p>{rows}')

page('policy.html', 'จริยธรรมและคำแนะนำผู้เขียน', f'''{crumbs(('index.html','หน้าแรก'), 'จริยธรรมและคำแนะนำผู้เขียน')}<h1>จริยธรรมและคำแนะนำผู้เขียน</h1>
<p><a href="#ethics">จริยธรรมการตีพิมพ์</a> · <a href="#guideline">คำแนะนำผู้เขียน</a> · <a href="#reference">การอ้างอิง</a></p>
<h2 id="ethics">จริยธรรมการตีพิมพ์</h2>
<h3>บรรณาธิการ</h3><ul><li>ตัดสินบทความจากคุณภาพและความสอดคล้องกับขอบเขตของวารสาร</li><li>ไม่เปิดเผยข้อมูลของผู้นิพนธ์และผู้ประเมินแก่ผู้ไม่เกี่ยวข้อง</li><li>ไม่พิจารณาบทความที่ตนมีผลประโยชน์ทับซ้อน</li><li>ตรวจการคัดลอกผลงาน และดำเนินการเมื่อพบการประพฤติผิด</li></ul>
<h3>ผู้ทรงคุณวุฒิ</h3><ul><li>ประเมินเฉพาะเรื่องที่เชี่ยวชาญ และให้เหตุผลทางวิชาการ</li><li>รักษาความลับของบทความ และไม่นำข้อมูลไปใช้ก่อนเผยแพร่</li><li>แจ้งบรรณาธิการเมื่อมีผลประโยชน์ทับซ้อน หรือพบความซ้ำซ้อน</li></ul>
<h3>ผู้นิพนธ์</h3><ul><li>ส่งผลงานของตนที่ไม่เคยตีพิมพ์ และไม่อยู่ระหว่างพิจารณาที่อื่น</li><li>ผู้มีชื่อทุกคนมีส่วนร่วมจริง และผู้ส่งบทความต้องเป็นผู้นิพนธ์</li><li>รายงานข้อมูลตามจริง อ้างอิงแหล่งที่มา และเปิดเผยแหล่งทุนกับผลประโยชน์ทับซ้อน</li></ul>
<h3>การวิจัยในมนุษย์และข้อมูลผู้ป่วย</h3><ul><li>งานวิจัยในมนุษย์ต้องระบุคณะกรรมการจริยธรรมและเลขที่รับรอง</li><li>รายงานผู้ป่วยต้องได้รับความยินยอมจากผู้ป่วยหรือผู้มีอำนาจตามกฎหมาย และตัดข้อมูลที่ระบุตัวตนออก</li><li>ผู้นิพนธ์เก็บหนังสือยินยอมไว้เอง ห้ามอัปโหลดเข้าระบบวารสาร</li></ul>
<h2 id="guideline">คำแนะนำผู้เขียน</h2>
<table class="jl-table"><tbody>
<tr><th scope="row">ไฟล์</th><td>Microsoft Word ตามแม่แบบของวารสาร {d('ไม่เกิน 15 หน้า')}</td></tr>
<tr><th scope="row">หน้าแรก</th><td>ชื่อเรื่อง ชื่อและสังกัดผู้นิพนธ์ทุกคน ทั้งไทยและอังกฤษ พร้อมอีเมลผู้ประสานงาน</td></tr>
<tr><th scope="row">บทคัดย่อ</th><td>ไทยและอังกฤษ {d('ภาษาละไม่เกิน 300 คำ')} คำสำคัญ 3–5 คำ</td></tr>
<tr><th scope="row">เนื้อเรื่อง</th><td>บทนำ วัตถุประสงค์ วิธีการ ผล อภิปราย สรุป และเอกสารอ้างอิง</td></tr>
<tr><th scope="row">ไฟล์ปกปิดชื่อ</th><td>แนบฉบับที่ไม่มีชื่อและสังกัดผู้นิพนธ์สำหรับผู้ประเมิน</td></tr></tbody></table>
<h2 id="reference">การอ้างอิง</h2><p>ใช้รูปแบบ {d('Vancouver')} ใส่หมายเลขตามลำดับที่อ้างในเนื้อเรื่อง และเขียนรายการอ้างอิงเป็นภาษาอังกฤษ</p>
<p><strong>วารสาร:</strong> Author AA, Author BB. Title of article. Abbreviated Journal Title. Year;Volume(Issue):Pages.</p>
<p><strong>หนังสือ:</strong> Author AA. Title of book. Edition. City: Publisher; Year.</p>
<p><strong>เว็บไซต์:</strong> Organization. Title [Internet]. Year [cited Year Month Day]. Available from: URL</p>''')

page('submit.html', 'วิธีส่งบทความ', f'''{crumbs(('index.html','หน้าแรก'), 'วิธีส่งบทความ')}<h1>วิธีส่งบทความ</h1>
<p>ผู้นิพนธ์ส่งบทความและติดตามผลด้วยตนเองผ่านระบบ ThaiJO วารสารไม่รับบทความทางอีเมลหรือไปรษณีย์</p>
<p class="jl-actions"><a class="jl-button" href="#">เข้าสู่ระบบเพื่อส่งบทความ</a> <a href="#">ลงทะเบียนผู้ใช้ใหม่</a></p>
<h2>เตรียมไฟล์ก่อนส่ง</h2>
<table class="jl-table"><tbody>
<tr><th scope="row">บทความฉบับปกปิดชื่อ</th><td>ไฟล์ Word ที่ไม่มีชื่อ สังกัด และข้อมูลที่บอกตัวผู้นิพนธ์ รวมถึงในคุณสมบัติของไฟล์</td></tr>
<tr><th scope="row">หน้าชื่อเรื่อง</th><td>ชื่อเรื่อง ชื่อและสังกัดผู้นิพนธ์ทุกคน ทั้งไทยและอังกฤษ พร้อมอีเมลผู้ประสานงาน</td></tr>
<tr><th scope="row">แบบรับรองการส่งบทความ</th><td>{d('ผู้นิพนธ์ทุกคนลงนาม')} <a href="#">ดาวน์โหลดแบบรับรอง</a></td></tr>
<tr><th scope="row">เลขที่รับรองจริยธรรม</th><td>สำหรับงานวิจัยในมนุษย์ ระบุชื่อคณะกรรมการและเลขที่รับรองในบทความ</td></tr></tbody></table>
<p><strong>ห้ามอัปโหลดข้อมูลที่ระบุตัวผู้ป่วยหรือหนังสือยินยอมของผู้ป่วย</strong> ให้ผู้นิพนธ์เก็บเอกสารเหล่านี้ไว้เอง</p>
<h2>ขั้นตอนการส่ง</h2>
<ol><li>ลงทะเบียนหรือเข้าสู่ระบบ แล้วเริ่มส่งบทความใหม่</li><li>เลือกภาษาและประเภทบทความ แล้วยืนยันเงื่อนไขการส่ง</li><li>อัปโหลดไฟล์ที่เตรียมไว้</li><li>กรอกชื่อเรื่อง บทคัดย่อ คำสำคัญ ผู้นิพนธ์ทุกคน และเอกสารอ้างอิง</li><li>ตรวจข้อมูลและกดยืนยัน ระบบจะส่งอีเมลแจ้งการรับบทความ</li></ol>
<h2>หลังส่งบทความ</h2>
<table class="jl-table"><thead><tr><th scope="col">ขั้นตอน</th><th scope="col">สิ่งที่เกิดขึ้น</th><th scope="col">ระยะเวลา</th></tr></thead><tbody>
<tr><th scope="row">ตรวจเบื้องต้น</th><td>บรรณาธิการตรวจขอบเขตและรูปแบบ</td><td>{d('ภายใน 2 สัปดาห์')}</td></tr>
<tr><th scope="row">ประเมิน</th><td>ผู้ทรงคุณวุฒิอย่างน้อย 2 คนประเมินในระบบ</td><td>{d('4–6 สัปดาห์')}</td></tr>
<tr><th scope="row">แก้ไข</th><td>ผู้นิพนธ์อัปโหลดฉบับแก้ไขและคำชี้แจงในระบบด้วยตนเอง</td><td>{d('ภายใน 2 สัปดาห์')}</td></tr>
<tr><th scope="row">แจ้งผล</th><td>บรรณาธิการแจ้งรับหรือไม่รับตีพิมพ์ทางระบบและอีเมล</td><td>{d('ภายใน 1 สัปดาห์')}</td></tr></tbody></table>
<p>อ่านรายละเอียดรูปแบบบทความที่<a href="policy.html#guideline">คำแนะนำผู้เขียน</a></p>''')

def article(fname, lang, title, crumb, labels, authors, kw, abstract, side):
    au = ''.join(f'<li><span class="name">{a}</span> <span class="affiliation">{f}</span></li>' for a, f in authors)
    ab = ''.join(f'<p><strong>{h}</strong> {t}</p>' for h, t in abstract)
    refs = ''.join(f'<p>{i}. Author {c}. Sample reference {i}. Sample Journal. 2025;{i}(1):1–10.</p>' for i, c in enumerate('ABC', 1))
    page(fname, title, f'''{crumb}<article class="obj_article_details"><h1 class="page_title">{title}</h1><div class="row"><div class="main_entry">
<section class="item authors"><h2 class="pkp_screen_reader">{labels[0]}</h2><ul class="authors">{au}</ul></section>
<section class="item keywords"><h2 class="label">{labels[1]}</h2><span class="value">{kw}</span></section>
<section class="item abstract"><h2 class="label">{labels[2]}</h2>{ab}</section>
<section class="item references"><h2 class="label">{labels[3]}</h2><div class="value">{refs}</div></section></div>
<div class="entry_details"><div class="item cover_image"><div class="sub_item"><a href="issue.html"><img src="assets/cover.svg" width="420" height="594" alt="{labels[4]}"></a></div></div>
<div class="item galleys"><ul class="value galleys_links"><li><a class="obj_galley_link pdf" href="#">PDF</a></li></ul></div>
<div class="item published"><section class="sub_item"><h2 class="label">{labels[5]}</h2><div class="value">2027-09-15</div></section></div>
<div class="item issue"><section class="sub_item"><h2 class="label">{labels[6]}</h2><div class="value"><a href="issue.html">{labels[7]}</a></div></section></div></div></div></article>''', lang=lang, cls='page page_article', side=side)

def language(cur):
    th, en = ('<strong>ภาษาไทย</strong>', '<a href="article-en.html" lang="en">English</a>') if cur == 'th' else ('<a href="article.html" lang="th">ภาษาไทย</a>', '<strong>English</strong>')
    return sidebar(f'<div class="pkp_block block_language"><h2 class="title">ภาษา / Language</h2><div class="content"><ul><li>{th}</li><li>{en}</li></ul></div></div>')

article('article.html', 'th', ARTICLES[0][1][0][0], crumbs(('index.html','หน้าแรก'), ('issue.html', ISSUE), 'นิพนธ์ต้นฉบับ'),
  ['ผู้แต่ง', 'คำสำคัญ', 'บทคัดย่อ', 'เอกสารอ้างอิง', 'ปกวารสาร ' + ISSUE, 'เผยแพร่แล้ว', 'ฉบับ', ISSUE],
  [('ผู้นิพนธ์ ก', 'โรงพยาบาลจิตเวชเลยราชนครินทร์'), ('ผู้นิพนธ์ ข', '[มหาวิทยาลัย ก]'), ('ผู้นิพนธ์ ค', '[โรงพยาบาลชุมชน ก]')],
  'โรคจิตเภท, การเยี่ยมบ้าน, การกินยาต่อเนื่อง, จิตเวชชุมชน',
  [('วัตถุประสงค์:', 'ข้อความตัวอย่าง ระบุสิ่งที่การศึกษาต้องการตอบ'), ('วิธีการ:', 'ข้อความตัวอย่าง ระบุรูปแบบการศึกษา กลุ่มตัวอย่าง เครื่องมือ และการวิเคราะห์'), ('ผล:', 'ข้อความตัวอย่าง ระบุผลหลักพร้อมค่าทางสถิติ ต้นแบบนี้ไม่มีผลวิจัยจริง'), ('สรุป:', 'ข้อความตัวอย่าง ระบุข้อสรุปและการนำไปใช้')],
  language('th'))
article('article-en.html', 'en', 'Effect of Home Visits on Medication Adherence among People with Schizophrenia in the Community (Sample Article)', crumbs(('index.html','Home'), ('issue.html','Vol. 1 No. 1 (2027): July – September'), 'Original Articles'),
  ['Authors', 'Keywords', 'Abstract', 'References', 'Journal cover, Vol. 1 No. 1', 'Published', 'Issue', 'Vol. 1 No. 1 (2027): July – September'],
  [('Author A', 'Loei Rajanagarindra Psychiatric Hospital'), ('Author B', '[University A]'), ('Author C', '[Community Hospital A]')],
  'schizophrenia, home visit, medication adherence, community psychiatry',
  [('Objective:', 'Sample text. State the question the study answers.'), ('Methods:', 'Sample text. State the design, participants, instruments and analysis.'), ('Results:', 'Sample text. Report the main results with statistics. This prototype contains no real findings.'), ('Conclusion:', 'Sample text. State the conclusion and its use in practice.')],
  language('en'))

(ROOT / 'CONFIRM.md').write_text('# ข้อความที่กองบรรณาธิการต้องยืนยัน\n\nข้อความเหล่านี้เป็นค่าตัวอย่างในต้นแบบ\n\n' + ''.join(f'- [ ] {re.sub("<[^>]+>", " ", s)}\n' for s in TO_CONFIRM))
