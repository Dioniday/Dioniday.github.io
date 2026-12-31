"""Generate the eight static portfolio pages from the same bilingual source. Python 3.10+."""
from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parents[1]
origin='https://dioniday.dev'
github='https://github.com/Dioniday'
behance='https://www.behance.net/dioniday'
tg='https://t.me/Dioniday'
names=['Денис Газутдинов','Denis Gazutdinov']
pages=['home','dev','cad','motion']
colors=['#6541db','#215cec','#007260','#b73b0d']
titles=[['Дизайн-инженер','Design Engineer'],['Fullstack-разработчик','Full-stack developer'],['Инженер САПР','CAD engineer'],['Моушн-дизайнер','Motion designer']]
directions=[['Главная','Home'],['Разработка','Development'],['Инженерия','Engineering'],['Дизайн и моушн','Design & motion']]
short=[['',''],['Веб-сервисы и приложения','Web services and apps'],['САПР и автоматизация','CAD and automation'],['Анимация и айдентика','Animation and branding']]
headlines=[
 ['Инженер.\nРазработчик.\nДизайнер.','Engineer.\nDeveloper.\nDesigner.'],
 ['Разрабатываю\nвеб-сервисы\nдля бизнеса.', 'I build web apps\nfor teams.'],
 ['Автоматизирую\nработу\nв САПР.', 'I automate\nCAD workflows.'],
 ['Создаю графику\nв движении.', 'I bring graphics\nto life.']]
summaries=[
 ['Проектирую интерфейсы, пишу код и автоматизирую работу инженеров. Создаю анимацию для рекламы и образовательных видео.', 'I design interfaces, build web apps and automate engineering work. I also create motion graphics for ads and educational videos.'],
 ['Спроектировал и внедрил IT Help Desk для проектного института, где работают около 160 человек. Перенёс больше 5 000 заявок и настроил вход через Active Directory.', 'I designed and deployed an IT help desk for an engineering firm, migrated over 5,000 tickets and integrated Active Directory.'],
 ['Преподаю САПР и разрабатываю инструменты для проектировщиков. Моя программа DoStructure готовит папки и чертежи для 17 отделов.', 'I teach CAD and build tools for engineers. My DoStructure application prepares project folders and drawings for 17 departments.'],
 ['Монтирую видео, анимирую титры и разрабатываю фирменный стиль. Среди работ — промо концерта «Руки Вверх!» и графика для курса Skillbox.', 'I edit video, animate titles and create visual identities. Selected work includes a concert promo for Ruki Vverh! and graphics for Skillbox.']]
# name, brief, image, link, format, disciplines
works=[
 (['IT Help Desk']*2,['Сервис заявок для проектного института. Спроектировал интерфейс, написал сервер и перенёс более 5 000 заявок.','Ticketing for around 160 employees. I built the interface and server, and migrated over 5,000 tickets.'],'/helpdesk/img/admin-dark.webp','/helpdesk/','Node.js · Express · SQL','dev'),
 (['DoПортал','DoPortal'],['Портал проектного института с шестью модулями и восемью ролями. Готов к пилотному внедрению.','An engineering portal with six modules and eight user roles. Ready for a pilot.'],'/assets/img/works/doportal-home.webp','/doportal/case/','.NET · Blazor · AutoCAD API','dev cad'),
 (['DoStructure']*2,['Приложение для 17 отделов. Создаёт папки проекта, связывает DWG и обновляет реестр Excel.','A desktop app for 17 departments. It creates folders, links DWG files and updates the Excel register.'],'/assets/img/works/dostructure-tile.webp','#dostructure','C# · WinForms · AutoCAD','cad dev'),
 (['Промо «Руки Вверх!»','Ruki Vverh! concert promo'],['Рекламный ролик концерта на стадионе «Волгоград Арена».','A concert spot for Volgograd Arena.'],'/assets/img/works/ruki-vverh-poster.webp','/assets/video/ruki-vverh-promo.mp4','Motion · 00:15','motion'),
 (['Курс Skillbox','Skillbox course'],['Графика и анимированные титры для серии обучающих интервью.','Animated titles and graphics for a series of educational interviews.'],'/assets/img/works/skillbox-course.webp','https://www.behance.net/gallery/170002697/Skilbox-kurs-upravlenie-shkoloj','Motion · Behance','motion'),
 (['Стиль для психолога','Visual identity'],['Логотип, палитра и визитки для психолога Анны Лебедевой.','Logo, color palette and business cards for psychologist Anna Lebedeva.'],'/assets/img/works/psychologist-cards.webp','https://www.behance.net/gallery/116653647/prezentacija-firmennogo-stilja-psihologa','Branding · Behance','motion')]
order=[[0,1,2,3,4,5],[0,1,2],[2,1],[3,4,5]]
jobs=[
 (['08.2026 — сейчас','08.2026 — present'],['Преподаватель САПР','CAD instructor'],['Институт САПР и ГИС','Institute of CAD and GIS'],['Преподаю проектирование и подготовку инженерной документации в САПР.','I teach CAD workflows for design and engineering documentation.']),
 (['07.2025 — 07.2026']*2,['Специалист САПР','CAD specialist'],['Нефтегазинжиниринг','Neftegazengineering'],['Настраивал AutoCAD и СмартЛЭП, обучал сотрудников. Разработал на C# программу для запуска проектов.','Supported AutoCAD and SmartLEP, trained users and built a C# tool to set up engineering projects.']),
 (['09.2022 — 07.2025']*2,['Инженер и дизайнер','Engineer and designer'],['Нефтегазинжиниринг','Neftegazengineering'],['Проектировал воздушные линии, создавал интерфейс AutoCAD на Visual LISP и участвовал в автоматизации BIM.','Designed overhead power lines, built an AutoCAD interface in Visual LISP and contributed to BIM automation.']),
 (['02.2022 — 06.2022']*2,['Инженер-проектировщик','Design engineer'],['РН-БашНИПИнефть','RN-BashNIPIneft'],['Разрабатывал рабочую и проектную документацию БКРУ.','Prepared detailed and design documentation for modular switchgear.']),
 (['2016 — сейчас','2016 — present'],['Моушн- и графический дизайнер','Motion and graphic designer'],['Фриланс','Freelance'],['Создаю проморолики, анимацию, оформление образовательных видео и фирменный стиль.','I create promotional videos, motion graphics, educational content and brand identities.']),
 (['06.2018 — 08.2019']*2,['Монтажёр','Video editor'],['Magic World Cinema']*2,['Собирал финальный монтаж, работал с ритмом сцен, цветом и звуком.','Edited final cuts, refined pacing and handled basic color and sound work.'])]
experience=[[0,1,2,4,3,5],[1,2,0],[0,1,2,3],[4,5,2]]
skills=['JavaScript · Node.js · Express · SQL · .NET · Blazor · C# · AutoCAD · Figma · After Effects',
 'JavaScript · HTML · CSS · Node.js · Express · SQLite · MariaDB · .NET · Blazor · EF Core · C#',
 'AutoCAD · SmartLEP · Visual LISP · AutoCAD API · C# · .NET · WinForms · Excel · BIM',
 'After Effects · Premiere Pro · Figma · Photoshop · Illustrator · InDesign']
education=[
 ['2026','Магистр дизайна с отличием, УГНТУ','Master of Design with honors, USPTU'],
 ['2021','Электроэнергетика и электротехника, УГАТУ','Electrical Power Engineering, USATU'],
 ['УКРТБ','Веб-разработка, учусь параллельно с работой','Web development, Ufa College of Radio Electronics (in progress)']]
def url(i,l):
 return ('/en/' if l else '/')+('' if not i else pages[i]+'/')
def pdf(i,l):
 return '/assets/resume/Gazutdinov-resume-'+(pages[i]+'-' if i else '')+['ru','en'][l]+'.pdf'
def icon(s):
 paths={'arrow':'M5 19 19 5M5 5h14v14','down':'M12 3v18m-7-7 7 7 7-7','play':'M6 3 21 12 6 21Z','moon':'M20 14A9 9 0 0 1 10 3a9 9 0 1 0 10 11Z','sun':'M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0','pdf':'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5','close':'M5 5l14 14M5 19 19 5','menu':'M3 7h18M3 17h18'}
 return f'<svg aria-hidden="true" class="i {s}" viewBox="0 0 24 24"><path d="{paths[s]}"/></svg>'
def page(i,l):
 def tr(a,b):return (a,b)[l]
 name=names[l];kind=pages[i];lang=tr('ru','en');contact=tr('Связаться','Contact');cv=tr('Резюме','Resume')
 def link(j):
  current=' aria-current="page"' if i==j else ''
  return f'<a href="{url(j,l)}"{current}>{directions[j][l]}</a>'
 arrows=icon('arrow')
 nav=''.join(link(j) for j in range(4))
 title=f'{name} — {titles[i][l]}'
 bio=summaries[i][l]
 ld={'@context':'https://schema.org','@type':'Person','name':name,'alternateName':'Dioniday','jobTitle':titles[i][l],'url':origin+url(i,l),'image':origin+'/assets/img/profile.webp','sameAs':[github,behance,tg],'email':'mailto:dioniday@internet.ru','telephone':'+79964035664','address':{'@type':'PostalAddress','addressLocality':tr('Уфа','Ufa'),'addressCountry':'RU'}}
 head=f'''<!doctype html>
<html lang="{lang}" data-page="{kind}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(bio)}">
<link rel="canonical" href="{origin+url(i,l)}">
<link rel="alternate" hreflang="ru" href="{origin+url(i,0)}"><link rel="alternate" hreflang="en" href="{origin+url(i,1)}"><link rel="alternate" hreflang="x-default" href="{origin+url(i,0)}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{escape(bio)}"><meta property="og:type" content="profile">
<meta property="og:url" content="{origin+url(i,l)}"><meta property="og:image" content="{origin}/assets/img/og-{lang}.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg"><link rel="preload" as="font" crossorigin href="/assets/fonts/montserrat-{tr('cyrillic','latin')}-wght-normal.woff2">
<script src="/js/head.js"></script><link rel="stylesheet" href="/assets/css/portfolio.css"><script defer src="/js/portfolio.js"></script>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{tr('К содержимому','Skip to content')}</a>
<header id="top"><div class="wrap bar">
<a class="brand" href="{url(0,l)}"><img width="42" height="42" src="/assets/img/profile-320.webp" alt="">{name}</a>
<nav id="nav" aria-label="{tr('Направления','Disciplines')}">{nav}<a class="compact" href="#works">{tr("Проекты","Projects")}</a><a class="compact" download href="{pdf(i,l)}">{cv} PDF</a><a class="compact" href="#contacts">{contact}</a></nav>
<div class="tools"><a class="lang" href="{url(i,1-l)}" hreflang="{tr('en','ru')}" aria-label="{tr('English','По-русски')}">{tr('EN','RU')}</a>
<button class="theme" aria-label="{tr('Сменить тему','Switch theme')}">{icon('moon')}{icon('sun')}</button>
<a class="contact" href="#contacts">{contact} {arrows}</a>
<button class="mobile" aria-expanded="false" aria-controls="nav" aria-label="{tr('Меню','Menu')}">{icon('menu')}{icon('close')}</button></div>
</div></header>'''
 lines=headlines[i][l].split('\n')
 headline='<br>'.join(lines[:-1])+f'<br><em>{lines[-1]}</em>'
 reel=f'<a class="btn light" data-play href="/assets/video/showreel.mp4">{icon("play")} {tr("Шоурил","Showreel")} <small>0:23</small></a>'
 primary=[f'<a class="btn" href="#works">{tr("Смотреть проекты","View projects")} {icon("down")}</a>',f'<a class="btn" href="/helpdesk/demo/">{tr("Демо Help Desk","Try Help Desk")} {arrows}</a>',f'<a class="btn" href="#dostructure">{tr("О DoStructure","Explore DoStructure")} {icon("down")}</a>',reel.replace('btn light','btn')][i]
 secondary=reel if i==0 else f'<a class="btn light" href="{pdf(i,l)}" download>{icon("pdf")} {cv} PDF</a>'
 graphic='orbit' if not i else kind
 hero=f'''<main id="main" class="wrap"><section class="hero"><div class="lead">
<div class="status"><b></b>{tr('Открыт к предложениям','Available for work')}<span>·</span>{tr('Уфа, удалённо','Ufa, remote')}</div>
<h1>{headline}</h1><p>{bio}</p><div class="actions">{primary}{secondary}</div></div>
<div class="art" aria-hidden="true"><div class="grid"></div><span>+</span><span>+</span><span>+</span><span>+</span><img width="640" height="640" src="/assets/img/{graphic}.webp" alt="" fetchpriority="high"></div></section>'''
 cards=''
 if not i:
  cards=f'<section class="paths"><h2>{tr("Направления","Disciplines")}</h2><div class="three">'
  for j in (1,2,3):
   cards+=f'''<a class="path {pages[j]}" href="{url(j,l)}"><span class="no">0{j} / {pages[j].upper()}</span><span class="go">{arrows}</span><img src="/assets/img/{pages[j]}.webp" width="150" height="150" alt=""><div><h3>{directions[j][l]}</h3><p>{short[j][l]}</p></div></a>'''
  cards+='</div></section>'
 filters='' if i else '<div class="filters" hidden>'+''.join(f'<button data-filter="{k}" aria-pressed="{str(j==0).lower()}">{directions[j][l] if j else tr("Все","All")}</button>' for j,k in enumerate(pages))+'</div>'
 projects=f'''<section id="works" class="block"><div class="row"><h2>{tr('Избранные проекты','Selected work')}</h2>{filters}</div><div class="three tiles">'''
 for n in order[i]:
  nm,desc,img,href,tag,groups=works[n]
  vid=' data-play' if href.endswith('.mp4') else ''
  badge=tr('Смотреть','Play') if vid else ('Behance' if href.startswith('http') else tr('Кейс','Case study' if n==2 else 'Case · RU'))
  projects+=f'''<article data-group="{groups}"><a href="{href}"{vid}><div class="cover"><img loading="lazy" src="{img}" alt="" width="600" height="360"><span>{badge} {icon("play") if vid else arrows}</span></div><small>{tag}</small><h3>{nm[l]}</h3><p>{desc[l]}</p></a></article>'''
 projects+='</div></section>'
 detail=''
 if i in (0,1,2):
  detail=f'''<details id="dostructure"><summary>{tr('Как работает DoStructure','How DoStructure works')}<span>+</span></summary><p>{tr('При запуске проекта главному инженеру нужно подготовить общую структуру для 17 отделов. Я разработал приложение на C# и Windows Forms, которое создаёт каталоги, связывает чертежи AutoCAD внешними ссылками и обновляет реестр объектов в Excel. В реестре можно отследить авторство.','Each project starts with a shared workspace for 17 departments. I built a C# and Windows Forms tool that creates directories, sets up external references in AutoCAD drawings and updates the Excel register with authorship information.')}</p><img src="/assets/img/works/dostructure-tile.webp" alt="DoStructure · DWG · XREF" loading="lazy" width="1600" height="900"></details>'''
 exp=''.join(f'<div class="job"><small>{jobs[n][0][l]}</small><div><h3>{jobs[n][1][l]}</h3><b>{jobs[n][2][l]}</b><p>{jobs[n][3][l]}</p></div></div>' for n in experience[i])
 edu=''.join(f'<p><b>{e[0] if not l or n!=2 else "UKRTB"}</b> · {e[l+1]}</p>' for n,e in enumerate(education))
 about=f'''<section class="block about" id="experience"><aside><h2>{tr('Обо мне','About me')}</h2><p>{titles[i][l]} · {tr('Уфа','Ufa')}</p><a download href="{pdf(i,l)}" class="btn">{icon('pdf')}{cv} PDF</a>
<h3 id="skills">{tr('Инструменты','Tools')}</h3><p>{skills[i]}</p><h3 id="education">{tr('Образование','Education')}</h3>{edu}</aside><div><h2>{tr('Опыт работы','Experience')}</h2>{exp}</div></section>'''
 footer=f'''</main><footer id="contacts"><div class="wrap"><h2>{tr('Давайте работать вместе','Let’s work together')}</h2>
<div class="actions"><a class="btn" href="{tg}">Telegram {arrows}</a><a href="mailto:dioniday@internet.ru">dioniday@internet.ru</a><a href="tel:+79964035664">+7 (996) 403-56-64</a></div>
<div class="foot"><b>© {name}</b><a href="{github}">GitHub</a><a href="{behance}">Behance</a><a href="/dioniday_site_card/">{tr('Все ссылки','All links')}</a><a href="#main">{tr('Наверх','Top')} ↑</a></div></div></footer>
<dialog aria-label="{tr('Просмотр видео','Video player')}"><button class="stop" aria-label="{tr('Закрыть','Close')}">{icon('close')}</button><video playsinline controls></video></dialog></body></html>'''
 return '\n'.join([head,hero,cards,projects,detail,about,footer])
if __name__=='__main__':
 for i in range(4):
  for l in (0,1):
   folder=root/url(i,l).lstrip('/')
   folder.mkdir(exist_ok=True,parents=True)
   (folder/'index.html').write_text(page(i,l),encoding='utf-8')
