#!/usr/bin/env python3
"""Build both static locales with the Python standard library only."""
from pathlib import Path
import html
import hashlib
import importlib.util
from etri_project import render_etri
from aligner_project import render_aligner

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('site_content', ROOT / 'content/site_content.py')
content = importlib.util.module_from_spec(spec)
spec.loader.exec_module(content)
BASE = 'https://jiwoo1105.github.io/jiwoo-portfolio/'
etri_spec = importlib.util.spec_from_file_location('etri_content', ROOT / 'content/etri_content.py')
etri = importlib.util.module_from_spec(etri_spec)
etri_spec.loader.exec_module(etri)
aligner_spec = importlib.util.spec_from_file_location('aligner_content', ROOT / 'content/aligner_content.py')
aligner = importlib.util.module_from_spec(aligner_spec)
aligner_spec.loader.exec_module(aligner)
PROJECTS = [etri.PROJECT, *content.PROJECTS]
# The capstone mask aligner sits right after Danzzan.
PROJECTS.insert(next(i for i, p in enumerate(PROJECTS) if p['slug'] == 'danzzan') + 1, aligner.PROJECT)
content.SUMMARIES['etri-music'] = etri.SUMMARY
content.SUMMARIES['mask-aligner'] = aligner.SUMMARY
content.CAPSTONE_AWARDS['mask-aligner'] = aligner.AWARD
# Keep Lunit and soccer adjacent in Other projects.
FEATURED = [p for p in PROJECTS if p['slug'] in ('etri-music','video-motion','danzzan','mask-aligner')]
OTHER = [next(p for p in PROJECTS if p['slug']==slug) for slug in ('conquer-health','soccer-analysis','fish-detection','medguard','medai-agent')]


def esc(value):
    return html.escape(str(value), quote=True)

def render(lang, slug=None):
    def t(value):
        return value[lang] if isinstance(value, dict) else value
    def L(ko, en):
        return ko if lang == 'ko' else en
    def version(name):
        return hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:10]
    project = next((p for p in PROJECTS if p['slug'] == slug), None)
    local_path = f'projects/{slug}.html' if slug else 'index.html'
    path = ('en/' if lang == 'en' else '') + local_path
    asset = ('../../' if slug else '../') + 'assets/' if lang == 'en' else ('../assets/' if slug else 'assets/')
    home = '../' if slug else './'
    alternate = ('../../' if slug else '../') + local_path if lang == 'en' else ('../en/' if slug else 'en/') + local_path
    title = t(project['title']) + ' — Park Jiwoo' if project else 'Park Jiwoo — AI / ML Engineer & Web Backend Developer'
    description = t(project['desc']) if project else t(content.HOME['description'])
    links = ''.join(f'<a href="{home}#{id}">{label}</a>' for id,label in [('work',L('프로젝트','Work')),('about',L('소개','About')),('publications',L('논문·수상','Publications')),('contact',L('연락','Contact'))])
    theme_label=L('다크 모드로 전환','Switch to dark mode')
    language_links = (f'<span lang="ko" aria-current="page">KO</span><a data-language-link href="{alternate}" lang="en" hreflang="en" aria-label="View this page in English">EN</a>' if lang=='ko' else f'<a data-language-link href="{alternate}" lang="ko" hreflang="ko" aria-label="이 페이지를 한국어로 보기">KO</a><span lang="en" aria-current="page">EN</span>')
    companion_script = f'<script type="module" src="{asset}companion-loader.js"></script>' if not project else ''
    showcase_script = f'<script src="{asset}motion-showcase.js" defer></script>' if project and project.get('showcase') else ''
    etri_css = (f'<link rel="stylesheet" href="{asset}aligner.css?v={version("aligner.css")}">' if not project or project.get("aligner") else '') + f'<link rel="stylesheet" href="{asset}etri.css?v={version("etri.css")}">' if not project or project.get("etri") or project.get("aligner") else ""
    head = f'''<!doctype html>
<html lang="{lang}" data-theme="light" translate="no"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google" content="notranslate">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}assets/hero.jpg">
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="ko" href="{BASE}{local_path}"><link rel="alternate" hreflang="en" href="{BASE}en/{local_path}">
<script src="{asset}preferences.js?v={version('preferences.js')}"></script><link rel="icon" href="{asset}favicon.svg" type="image/svg+xml"><link rel="preload" as="font" href="{asset}pretendard.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset}site.css?v={version('site.css')}"><link rel="stylesheet" href="{asset}refresh.css?v={version('refresh.css')}"><link rel="stylesheet" href="{asset}portfolio.css?v={version('portfolio.css')}"><script src="{asset}site.js?v={version('site.js')}" defer></script>{companion_script}{showcase_script}{etri_css}</head>
<body class="{'project-page' if slug else 'home'}"><a class="skip-link" href="#main">{L('본문으로 바로가기','Skip to content')}</a>
<header class="site-header {'hero-header' if not slug else ''}"><a class="brand" href="{home}" aria-label="{L('박지우 홈','Park Jiwoo home')}"><span class="brand-symbol">©</span><span>Park Jiwoo</span></a>
<div class="header-controls"><nav class="desktop-nav" aria-label="{L('주요 메뉴','Main navigation')}">{links}</nav><div class="language-switch" aria-label="{L('언어','Language')}">{language_links}</div><button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false" aria-label="{theme_label}" title="{theme_label}"><span class="theme-symbol" aria-hidden="true">◐</span><span class="theme-label">{L('다크','Dark')}</span></button><button class="menu-trigger" type="button" aria-controls="menu-dialog" aria-haspopup="dialog"><span class="menu-dot"></span>{L('메뉴','Menu')}</button></div></header>
<dialog id="menu-dialog" class="menu-dialog" aria-labelledby="menu-title"><div class="menu-top"><span id="menu-title">{L('메뉴','Navigation')}</span><button class="menu-close" aria-label="{L('메뉴 닫기','Close menu')}" type="button">{L('닫기','Close')} <span aria-hidden="true">×</span></button></div><nav aria-label="{L('모바일 메뉴','Mobile navigation')}">{links}</nav><a class="menu-email" href="mailto:psskej00@gmail.com">psskej00@gmail.com</a></dialog><main id="main">'''

    def external(label, url):
        return f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{t(label)} <span aria-hidden="true">↗</span></a>'

    def story(s):
        result=''
        if s.get('visual'):
            v=s['visual']
            result+='<div class="case-story'+(' case-story-wide' if v.get('wide') else '')+'"><div class="story-visual">'
            if v.get('video'):
                result+=f'<figure><video controls playsinline preload="none" poster="{asset}{v["poster"]}" aria-label="{esc(t(v["caption"]))}"><source src="{asset}{v["video"]}" type="video/mp4"><a href="{asset}{v["video"]}">{L("영상 파일 열기","Open video file")}</a></video><figcaption>{t(v["caption"])}</figcaption></figure>'
            elif v.get('images'):
                result+='<div class="story-images'+(' story-phones' if v.get('phones') else '')+'">'
                for src,caption in v['images']:
                    result+=f'<figure><a class="evidence-open" href="{asset}{src}" target="_blank" rel="noopener" aria-label="{esc(t(caption))} — {L("원본 크게 보기 (새 탭)","View full size (new tab)")}"><img src="{asset}{src}" alt="{esc(t(caption))}" loading="lazy"><span class="evidence-expand" aria-hidden="true">↗</span></a><figcaption>{t(caption)}</figcaption></figure>'
                result+='</div>'
            elif v.get('flow'):
                result+=f'<figure class="story-diagram"><div class="diagram-heading">{t(v["caption"])}</div><ol>'
                for name,desc in v['flow']:
                    result+=f'<li><strong>{t(name)}</strong><span>{t(desc)}</span></li>'
                result+=f'</ol><figcaption>{L("구현·실험 기록을 정리한 설명도", "Diagram reconstructed from implementation and experiment records")}</figcaption></figure>'
            result+='</div><div class="story-copy">'
        result+=''.join(f'<p>{t(text)}</p>' for text in s['paragraphs'])
        if s.get('outcome'):
            result+=f'<div class="story-outcome"><strong>{L("확인한 결과","What I verified")}</strong><p>{t(s["outcome"])}</p></div>'
        if s.get('visual'):result+='</div></div>'
        for step in s.get('supporting', []):
            result+=f'<div class="story-support" id="{step["id"]}"><h4>{t(step["title"])}</h4>'+story(step)+'</div>'
        if s.get('insight'):
            result+=f'<div class="story-insight"><span>{L("이 난제에서 배운 점" if s.get("challenge") else "이 프로젝트에서 배운 점","What I learned")}</span><p>{t(s["insight"])}</p></div>'
        if s.get('evidence'):
            result+='<div class="story-evidence">'+''.join(external(label,url) for label,url in s['evidence'])+'</div>'
        return result

    def stats(items, cls='case-results'):
        return f'<dl class="{cls}">' + ''.join(f'<div><dt>{t(label)}</dt><dd>{t(value)}</dd></div>' for value,label in items) + '</dl>'

    def health():
        steps=[L('의료 질문','Medical query'),L('필요한 근거 조회','Evidence lookup'),L('본문을 생성 입력에 전달','Pass evidence to the model'),L('답변의 근거·완결성 검수','Review evidence use & completeness')]
        return f'<div class="health-story"><div class="visual-label">Conquer Health / AIM</div><p class="visual-title">{L("근거 조회부터,<br>완결된 답변까지.","From evidence retrieval<br>to a complete answer.")}</p><ol class="evidence-flow">'+''.join(f'<li><span>{i:02d}</span>{step}</li>' for i,step in enumerate(steps,1))+f'</ol><div class="visual-result"><strong>46.51</strong><span>{L("팀 최종 3라운드 평균<br>HealthBench 벤치마크 1위","Team final three-round average<br>1st in the HealthBench benchmark")}</span></div></div>'

    def tracking():
        return f'''<div class="tracking-story"><div class="visual-label">Motion data / Identity review</div><p class="visual-title">{L('같은 사람의 움직임을,<br>끝까지 연결하기.','Keeping motion connected<br>to the same person.')}</p><div class="track-case"><div class="track-case-heading"><span>01 / {L('누락 후 같은 ID 복귀','Same ID after a gap')}</span><strong>ID 5</strong></div><div class="track-rail"><span>ID 5</span><i class="track-gap">18 frames</i><span>ID 5</span></div><p>{L('약 0.60초의 공백만 제외 후보','Exclude only the ~0.60-second gap')}</p></div><div class="track-case"><div class="track-case-heading"><span>02 / {L('새 ID와 타인 오연결','New ID & wrong association')}</span><strong>ID 4 → 28</strong></div><div class="track-rail track-rail-switch"><span>ID 4</span><i>f819 → f820</i><span>ID 28</span></div><p>{L('f899: 기존 ID 4가 다른 사람에게 연결됨','f899: the old ID 4 is on a different person')}</p></div><div class="tracking-footer"><span>M09 · PHALP / HMR 2.0</span><span>{L('검수 기록 도식','Review-record diagram')}</span></div></div>'''

    def media(p, detail=False):
        caption=t(p['caption'])
        cover=p.get('cover') if not detail else None
        if cover: caption=t(cover['caption'])
        if p.get('video'):
            video_id='preview-'+p['slug']
            video=p['video']
            if detail: video=p.get('detail_video',video)
            if cover: video=cover['video']
            poster=cover['poster'] if cover else p['poster']
            attrs='controls preload="metadata"' if detail else 'data-preview controls muted loop preload="none"'
            result=f'<video id="{video_id}" class="project-preview-video" {attrs} playsinline poster="{asset}{poster}" aria-label="{esc(caption)}"><source src="{asset}{video}" type="video/mp4"><a href="{asset}{video}">{L("시연 영상 보기","Open demo video")}</a></video>'
            if cover:
                result+=f'<div class="motion-cover-labels" aria-hidden="true"><strong class="cover-heading">{L("영상에서 모션으로","Video to motion")}</strong><span class="cover-input">{L("원본 영상","Source video")}</span><span class="cover-track">{L("인물 추적","Person tracking")}<small>PHALP · ID 9</small></span><span class="cover-output">{L("3D 모션","3D motion")}<small>SMPL / MuJoCo</small></span><span class="cover-scope">{L("실제 메쉬 · 고정 루트 재생","Actual mesh · Fixed-root replay")}</span><svg class="cover-connectors" viewBox="0 0 960 720" fill="none"><path d="M176 312v38m-7-7 7 7 7-7M328 487h27m-7-7 7 7-7 7"/></svg></div>'
            if not detail: result+=f'<button class="preview-toggle" type="button" data-preview-toggle aria-controls="{video_id}" aria-label="{esc(caption)} {L("재생","Play")}"><span aria-hidden="true">▶</span><span class="preview-button-label">{L("재생","Play")}</span></button>'
        elif p.get('visual')=='health': result=health()
        elif p.get('visual')=='tracking': result=tracking()
        else: result=''.join(f'<img src="{asset}{img}" alt="{esc(caption)} {i+1}" loading="lazy">' for i,img in enumerate(p['images']))
        if detail:
            cls='case-demo '+('health-demo' if p.get('visual') in ('health','tracking') else 'phones-demo' if len(p.get('images',[]))>=2 else 'image-demo' if p.get('images') else '')
            return f'<figure class="{cls}"><div>{result}</div><figcaption>{caption}</figcaption></figure>'
        cls='health-preview' if p.get('visual') in ('health','tracking') else 'still-preview danzzan-still' if len(p.get('images',[]))>=2 else 'still-preview fish-preview' if p.get('images') else 'mesh-preview'
        if cover:
            return f'<figure class="project-visual motion-cover-figure"><div class="preview-media motion-cover">{result}</div><figcaption><span>{L("선수 추적 · SMPL 복원 · G1 재생","Tracking · SMPL reconstruction · G1 replay")}</span><a href="projects/{p["slug"]}.html#demo">{L("단계별 시연","Explore the stages")} <span aria-hidden="true">↗</span></a></figcaption><a class="robot-preview-link" href="projects/{p["slug"]}.html#simulation"><img src="{asset}motion/g1-replay.jpg" alt="{L("MuJoCo에서 관절 목표를 재생하는 Unitree G1","Unitree G1 playing joint targets in MuJoCo")}" width="96" height="64" loading="lazy"><span>{L("로봇 시뮬레이션","Robot simulation")}<small>Unitree G1 · MuJoCo</small></span><span aria-hidden="true">↗</span></a></figure>'
        return f'<figure class="project-visual"><div class="preview-media {cls}">{result}</div><figcaption>{caption}</figcaption></figure>'

    def facts(p, compact=False, card=False):
        rows=[(L('직접 담당','My contribution'),p.get('role_items',p['role']),False)]
        rows+=p.get('card_facts',p.get('facts',[])) if card else p.get('facts',[])
        if compact: rows=rows[:2]
        result='<dl class="project-facts">'
        for label,value,emphasis in rows:
            value_html='<ul class="role-items">'+''.join(f'<li><strong>{t(task)}</strong><span>{t(tech)}</span></li>' for task,tech in value)+'</ul>' if isinstance(value,list) else t(value)
            result+=f'<div><dt>{t(label)}</dt><dd class="{"fact-highlight" if emphasis else ""}">{value_html}</dd></div>'
        if not compact: result+=f'<div><dt>{L("사용 기술","Technologies")}</dt><dd class="tech-list">'+''.join(f'<span>{esc(tag.strip())}</span>' for tag in p.get('display_stack',p['stack']).split('/'))+'</dd></div>'
        return result+'</dl>'

    def showcase(p):
        demo=p['showcase']; stages=demo['stages']; first=stages[0]
        result=f'<section id="demo" class="motion-showcase section-wrap" data-motion-showcase aria-labelledby="demo-heading"><div class="motion-heading"><div><span class="eyebrow">VIDEO → MOTION DATA</span><h2 id="demo-heading">{t(demo["title"])}</h2></div><p>{L("같은 선수 · 단계별 실제 출력","One player · Actual outputs by stage")}</p></div>'
        result+=f'<div class="motion-stages" role="group" aria-label="{L("시연 단계 선택","Choose a demo stage")}" hidden>'
        for i,s in enumerate(stages):
            result+=f'<button type="button" aria-pressed="{str(i==0).lower()}" aria-controls="motion-player" data-stage data-src="{asset}{s["video"]}" data-poster="{asset}{s["poster"]}" data-title="{esc(t(s["title"]))}" data-description="{esc(t(s["description"]))}"><span>{"↔" if i==0 else f"{i:02d}"}</span>{t(s["label"])}</button>'
        result+=f'</div><div class="motion-player-frame"><video id="motion-player" controls playsinline loop muted preload="metadata" poster="{asset}{first["poster"]}" aria-labelledby="motion-stage-title" aria-describedby="motion-stage-description"><source src="{asset}{first["video"]}" type="video/mp4"><a href="{asset}{first["video"]}">{L("영상 파일 열기","Open video file")}</a></video></div>'
        result+=f'<div class="motion-caption"><div aria-live="polite" aria-atomic="true"><h3 id="motion-stage-title">{t(first["title"])}</h3><p id="motion-stage-description">{t(first["description"])}</p></div><label class="motion-speed" hidden>{L("재생 속도","Playback speed")}<select data-playback-speed aria-label="{L("영상 재생 속도","Video playback speed")}"><option value="0.5">0.5×</option><option value="1" selected>1×</option><option value="2">2×</option></select></label></div><p class="motion-error" role="status" hidden></p>'
        result+='<noscript><div class="motion-fallback">'+''.join(f'<a href="{asset}{s["video"]}">{t(s["label"])}</a>' for s in stages)+'</div></noscript>'
        result+=f'<p class="motion-source">{L("영상 출처","Footage")}: {external("FIBA Basketball · Slovenia v France, U20 EuroBasket 2024", demo["source"])} <span>15:35–15:41 · 60 FPS · ID 9 / #21</span></p>'
        result+=f'<div class="motion-pipeline"><div class="motion-pipeline-heading"><h3>{L("영상이 데이터가 되는 과정","From video to motion data")}</h3><span>{L("단계를 눌러 결과 확인","Select a stage above to inspect its output")}</span></div><ol>'
        for title,desc in demo['pipeline']:
            result+=f'<li><strong>{t(title)}</strong><span>{t(desc)}</span></li>'
        result+=f'</ol><p class="motion-scope">{t(demo["scope"])}</p></div></section>'
        return result

    def affiliation(p):
        mark=p.get('affiliation')
        if not mark: return ''
        result=f'<div class="project-affiliation affiliation-{mark["kind"]}"><span class="affiliation-logo"><img src="{asset}{mark["logo"]}" alt="{esc(mark["alt"])}" loading="lazy"></span><span>{t(mark["label"])}</span></div>'
        if p.get('field_video'):
            result+=f'<a class="field-video-link" href="{asset}{p["field_video"]["video"]}" data-video-dialog="field-video-{p["slug"]}"><span class="field-video-play" aria-hidden="true">▶</span><span>{L("입장 영상 자세히 보기", "Watch the entry video")}</span><small>{L("약 10초", "10 sec")}</small><span aria-hidden="true">↗</span></a>'
        return result

    def field_video_dialog(p):
        video=p['field_video']; ident='field-video-'+p['slug']
        return f'<dialog class="field-video-dialog" id="{ident}" aria-labelledby="{ident}-title" aria-describedby="{ident}-description"><div class="field-video-header"><div><span class="eyebrow">DANZZAN × Npay</span><h2 id="{ident}-title">{t(video["title"])}</h2></div><button type="button" data-close-video aria-label="{L("영상 닫기", "Close video")}" autofocus>×</button></div><video controls playsinline preload="none" poster="{asset}{video["poster"]}" data-src="{asset}{video["video"]}" aria-label="{esc(t(video["title"]))}"></video><div class="field-video-caption"><p id="{ident}-description">{t(video["description"])}</p><span>{L("현장 영상 · 무음", "On-site footage · No audio")}</span></div><p class="field-video-error" role="status" hidden>{L("영상을 불러오지 못했습니다.", "The video could not be loaded.")} <a href="{asset}{video["video"]}">{L("영상 파일 열기", "Open video file")} ↗</a></p></dialog>'

    def publication(detail=False):
        paper_title=L('머신러닝을 이용한 자세 분석 기반 축구 드리블 평가 프로그램 개발','Development of a Machine Learning-Based Pose Analysis Program for Evaluating Soccer Dribbling')
        authors=L('신현석 · <strong>박지우</strong> · 김보은 · 이선경','Hyunsek Shin · <strong>Jiwoo Park</strong> · Boeun Kim · Sunkyoung Lee')
        venue=L('대한체육학회지','Journal of the Korean Society of Physical Education')
        society=L('대한체육학회','Korean Society of Sport and Exercise Sciences')
        icon='<svg viewBox="0 0 32 38" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 2h14l8 8v26H5V2Z"/><path d="M19 2v9h8M10 18h12M10 24h12M10 30h7"/></svg>'
        action=(f'<a href="{home}#publications">{L("논문 목록", "Publications")} ↗</a>' if detail else f'<a href="projects/soccer-analysis.html">{L("연구 프로젝트 보기", "Explore the research project")} ↗</a>')
        return f'<section class="publications section-wrap" id="publications" aria-labelledby="publications-title"><div class="section-heading"><h2 id="publications-title">{L("논문", "Publications")}</h2></div><article class="publication-card"><div class="paper-icon">{icon}</div><div class="publication-copy"><span class="publication-status">{L("게재 승인 · 게재 대기", "Accepted · Awaiting publication")}</span><h3>{paper_title}</h3><p class="publication-authors">{authors}</p><p class="publication-venue">{venue}</p><div class="publication-links">{action}</div></div></article></section>'

    def trophy():
        return '<span class="award-emblem" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3h10v5c0 4-2 6-5 6S7 12 7 8V3Z"/><path d="M7 5H4v2a4 4 0 0 0 4 4m9-6h3v2a4 4 0 0 1-4 4M12 14v5m-4 2h8m-7-2h6"/></svg></span>'

    def capstone_badge(p):
        award=content.CAPSTONE_AWARDS.get(p['slug'])
        issuer=L("SW중심대학사업단", "SW-Centered University Program")
        if p['slug']=='conquer-health':
            award={'ko':'벤치마크상','en':'Benchmark Award'}
            issuer=L('루닛 · Conquer Health', 'Lunit · Conquer Health')
        if not award: return ''
        if award.get('issuer'): issuer=t(award['issuer'])
        return f'<div class="capstone-badge">{trophy()}<span class="award-badge-copy"><strong>{t(award)}</strong><small>{issuer}</small></span></div>'

    def card(p, featured=True):
        url=f'projects/{p["slug"]}.html'
        card_label='' if p['slug']=='video-motion' else f'<span>{t(p.get("team",p["category"]))}</span>'
        result=f'<article id="{p["slug"]}" class="project-card {"project-card-featured" if featured else "project-card-small"}">{media(p)}<div class="project-card-copy"><div class="project-card-meta">{card_label}<span>{t(p["period"])}</span></div><h3><a href="{url}">{t(p.get("card_title", p["title"]))}<span aria-hidden="true">↗</span></a></h3><p class="project-summary">{t(content.SUMMARIES[p["slug"]])}</p>'
        result+=capstone_badge(p)
        if p['slug']=='soccer-analysis':
            result+=f'<a class="project-publication-badge" href="#publications"><svg viewBox="0 0 32 38" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 2h14l8 8v26H5V2Z"/><path d="M19 2v9h8M10 18h12M10 24h12M10 30h7"/></svg><span><strong>{L("대한체육학회지 게재 승인", "Accepted · Journal of the Korean Society of Physical Education")}</strong><small>{L("KCI 등재지 · 게재 대기", "KCI-indexed journal · Awaiting publication")}</small></span><span aria-hidden="true">↗</span></a>'
        result+=affiliation(p)
        result+=facts(p,compact=not featured,card=True)
        result+=f'<div class="project-card-links"><a href="{url}">{L("프로젝트 읽기","Read the case study")} <span aria-hidden="true">→</span></a>{external("GitHub",p["repo"])}</div></div></article>'
        return result

    def technologies():
        result=f'<div class="technologies about-technologies" id="technologies" role="region" aria-labelledby="technologies-title"><div class="technology-heading"><h3 id="technologies-title">{L("주로 사용하는 기술", "What I build with")}</h3><p>{L("영상 분석과 서비스 개발에 직접 적용한 기술입니다.", "Tools I use for video analysis and software development.")}</p></div><div class="technology-grid">'
        for group in content.TECHNOLOGIES:
            result+=f'<article class="technology-group"><h4>{t(group["title"])}</h4><ul class="technology-tags">'+''.join(f'<li>{esc(tag)}</li>' for tag in group['tags'])+'</ul>'
            result+=f'<p>{t(group["description"])}</p><div class="technology-projects">'+''.join(f'<a href="projects/{slug}.html">{t(label)} <span aria-hidden="true">↗</span></a>' for slug,label in group['links'])+'</div></article>'
        result+='</div>'
        rows=[
            (L('협업 도구·방식', 'Collaboration'), L('팀 소통 · 이슈별 작업 관리 · PR 기반 변경 공유', 'Team communication · Issue tracking · Changes shared through PRs'), content.COLLABORATION_TECH+[L('스프린트·데일리 스크럼', 'Sprints & daily scrums')], ' technology-collaboration')
        ]
        for title,description,tags,extra in rows:
            result+=f'<div class="technology-workflow{extra}"><div><h4>{title}</h4><p>{description}</p></div><ul class="technology-tags">'+''.join(f'<li>{esc(tag)}</li>' for tag in tags)+'</ul></div>'
        return result+f'<a class="about-work-link" href="#work">{L("제가 만든 것들", "See what I’ve built")} <span aria-hidden="true">↘</span></a></div>'

    if not project:
        body=f'''<section class="hero" aria-labelledby="hero-title"><img class="hero-photo" src="{asset}hero.jpg" srcset="{asset}hero-mobile.jpg 1600w, {asset}hero.jpg 3600w" sizes="100vw" alt="{L('산과 호수 위에서 패러글라이딩을 즐기는 박지우','Jiwoo paragliding above mountains and a lake')}" width="3600" height="3150" fetchpriority="high"><div class="hero-introduction"><p class="hero-identity">{L('박지우','Jiwoo Park')} <span>{L('AI / ML 엔지니어 · 웹 백엔드 개발자','AI / ML Engineer · Web Backend Developer')}</span></p><h1 id="hero-title">{t(content.HOME['headline'])}</h1></div><div class="hero-bottom"><a class="hero-scroll" href="#about">{L('아래로 둘러보기','Take a look around')} <span aria-hidden="true">↓</span></a><button class="motion-toggle" data-motion-toggle aria-pressed="false" type="button"><span class="motion-symbol" aria-hidden="true">Ⅱ</span><span class="motion-label">{L('움직임 멈추기','Pause motion')}</span></button></div></section>
<section class="about section-wrap" id="about" aria-labelledby="about-title"><div class="companion" data-companion><div class="companion-stage"><img class="companion-placeholder" src="{asset}companion-fallback.svg" alt="{L('컴퓨터 앞에서 작업하는 작은 강아지','A little dog working at a computer')}" width="600" height="450" loading="lazy"><canvas aria-hidden="true"></canvas><span class="companion-bubble" data-companion-status role="status"></span></div><div class="companion-caption"><span>{L('작은 작업실에서.','At the little desk.')}</span><button type="button" data-companion-greet hidden>{L('인사하기','Say hello')} <span aria-hidden="true">✳</span></button></div></div><div class="about-copy"><span class="eyebrow">{L('안녕하세요, 박지우입니다.','A little about Jiwoo.')}</span><h2 id="about-title">{t(content.HOME['about_title'])}</h2>''' + ''.join(f'<p>{t(p)}</p>' for p in content.HOME['about']) + f'''</div>{technologies()}</section>
<section class="work section-wrap" id="work" aria-labelledby="work-title"><div class="section-heading work-heading"><div><h2 id="work-title">Selected work</h2><p>{L('직접 만들고, 실험하고, 운영했습니다.','Built, tested, and put to work.')}</p></div><button class="work-motion-toggle" type="button" data-motion-toggle aria-pressed="false"><span class="motion-symbol" aria-hidden="true">Ⅱ</span><span class="motion-label">{L('애니메이션 멈추기','Pause motion')}</span></button></div><div class="featured-work">''' + ''.join(card(p) for p in FEATURED) + f'''</div><div class="other-work"><div class="section-heading other-work-heading"><div><h2>{L('다른 프로젝트','Other projects')}</h2><p>{L('호기심이 이어진 곳들.','Where curiosity led next.')}</p></div></div><div class="other-project-grid">''' + ''.join(card(p,False) for p in OTHER) + f'''</div></div><a class="text-link github-work" href="https://github.com/jiwoo1105" target="_blank" rel="noopener noreferrer">{L('GitHub에서 더 보기','Explore more on GitHub')} ↗</a></section>
{publication()}<section class="credentials section-wrap" id="credentials" aria-labelledby="credentials-title"><div class="section-heading credentials-heading"><div><h2 id="credentials-title">{L('수상·자격·교육','Awards & credentials')}</h2><p>{L('함께 만든 성과, 꾸준히 쌓아온 배움.','Team achievements and continued learning.')}</p></div></div><div class="credential-list">'''
        rows=[
            ('2026-12-03',L('팀 수상','Team award'),L('AI 비전 기반 통합 노광공정 시스템 · 은상','AI vision-based integrated lithography system · Silver Award'),
             L('단국대학교 공과대학 · 2026 캡스톤디자인(종합설계) 경진대회 · autoalign 팀','Dankook University College of Engineering · 2026 Capstone Design Competition · Team autoalign'),
             'projects/mask-aligner.html',L('프로젝트 보기','View project'),False),
            ('2026-11-27',L('팀 수상','Team award'),L('로봇학습데이터 구축 파이프라인 · 장려상','Robot Learning Data Pipeline · Encouragement Award'),
             L('SW중심대학사업단 · 2026년 캡스톤페스티벌','SW-Centered University Program · 2026 Capstone Festival'),
             'projects/video-motion.html',L('프로젝트 보기','View project'),False),
            ('2026-11-27',L('팀 수상','Team award'),L('단짠 · 최우수상','Danzzan · Top Excellence Award'),
             L('SW중심대학사업단 · 2026년 캡스톤페스티벌','SW-Centered University Program · 2026 Capstone Festival'),
             'projects/danzzan.html',L('프로젝트 보기','View project'),False),
            ('2026-10-21 ~ 2026-11-11',L('우수교육생 선정','Outstanding participant'),L('Pre-SKALA 부트캠프 1기 우수교육생','Pre-SKALA Bootcamp — Cohort 1 Outstanding Participant'),
             L('SK AX가 운영하는 온라인 AI 부트캠프에서 AI 에이전트 개발 교육을 이수하고 우수교육생으로 선정','Completed AI agent development training in SK AX’s online AI bootcamp and was selected as an outstanding participant'),
             None,None,False),
            ('2026-08-22',L('팀 수상','Team award'),L('Conquer Health · 벤치마크상','Conquer Health · Benchmark Award'),
             L('루닛 · AIM 팀 · HealthBench 최종 평가 14개 팀 중 1위','Lunit · Team AIM · 1st of 14 teams in the final HealthBench-based evaluation'),
             'projects/conquer-health.html#award',L('수상 내용','View award'),False),
            ('2025-06-27',L('자격','Qualification'),'SQLD · '+L('SQL 개발자','SQL Developer'),
             L('한국데이터산업진흥원 · 국가공인 자격 취득','Korea Data Agency · Nationally accredited qualification'),None,None,False),
            ('2026-07-23',L('교육 수료','Course completed'),'Agentic AI Foundations','Amazon Web Services',
             asset+'aws-agentic-ai.pdf',L('수료증','Certificate'),True),
            ('2026-07-22',L('교육 수료','Course completed'),'Generative AI Essentials on AWS','Amazon Web Services',
             asset+'aws-generative-ai.pdf',L('수료증','Certificate'),True)]
        groups=[('awards',L('수상','Awards'),[rows[0],rows[2],rows[1],rows[4]]),
                ('qualifications',L('자격','Qualifications'),[rows[5]]),
                ('education',L('교육','Education'),[rows[3],('2026-07',L('교육 수료','Course completed'),'Agentic AI Foundations &amp; Generative AI Essentials on AWS','Amazon Web Services',None,None,False)])]
        for group_id,group_title,entries in groups:
            body+=f'<section class="credential-group" aria-labelledby="{group_id}-title"><h3 id="{group_id}-title" class="credential-group-title">{group_title}</h3>'
            for date,kind,name,issuer,url,action_label,new_tab in entries:
                attrs=' target="_blank" rel="noopener noreferrer"' if new_tab else ''
                action=f'<a href="{url}"{attrs} aria-label="{esc(name)} · {action_label}">{action_label} <span aria-hidden="true">↗</span></a>' if url else ''
                if name.startswith('Agentic AI Foundations &amp;'):
                    action=f'<div class="credential-certificates"><a href="{asset}aws-agentic-ai.pdf" target="_blank" rel="noopener noreferrer">{L("Agentic AI 수료증", "Agentic AI certificate")} ↗</a><a href="{asset}aws-generative-ai.pdf" target="_blank" rel="noopener noreferrer">{L("Generative AI 수료증", "Generative AI certificate")} ↗</a></div>'
                date_markup=f'<time datetime="{date}">{date.replace("-",".")}</time>' if date else ''
                if date and ' ~ ' in date:
                    start,end=date.split(' ~ ')
                    date_markup=f'<span class="credential-period">{L("교육 기간","Training period")}</span><span class="credential-date-range"><time datetime="{start}">{start.replace("-",".")}</time>–<time datetime="{end}">{end.replace("-",".")}</time></span>'
                title=name
                description=issuer
                if group_id=='awards':
                    project_name,award=name.rsplit(' · ',1)
                    title=f'{trophy()}<span>{award}</span>'
                    organizer,separator,event=issuer.partition(' · ')
                    description=f'<span class="credential-project">{project_name}</span><strong class="credential-organizer">{organizer}</strong><span class="credential-event">{event}</span>'
                body+=f'<article class="credential-row credential-entry"><div class="credential-meta">{date_markup}</div><div class="credential-copy"><h4 class="{"award-heading" if group_id=="awards" else ""}">{title}</h4><p>{description}</p></div>{action}</article>'
            body+='</section>'
        body+=f'''</div></section><section class="contact contact-refresh section-wrap" id="contact" aria-labelledby="contact-title">
<div class="contact-intro"><h2 id="contact-title">Let’s talk.</h2><p class="contact-invitation">{L('함께 만들고 싶은 것이 있다면,<br>편하게 이야기해요.','Have something in mind?<br>I’d love to hear about it.')}</p><p class="contact-context">{L('AI 연구와 서비스 개발,<br>그리고 함께할 기회에 관해.','About AI research, software,<br>and opportunities to work together.')}</p></div>
<div class="contact-letter"><div class="letter-top"><div class="letter-recipient"><span>{L('받는 사람','To')}</span><strong>{L('박지우','Jiwoo Park')}</strong><small>{L('AI / ML 엔지니어 · 웹 백엔드 개발자','AI / ML Engineer · Web Backend Developer')}</small></div><div class="letter-stamp" aria-hidden="true"><svg viewBox="0 0 64 64" fill="none"><path d="M12 29 53 12 36 53 29 35 12 29Z"/><path d="m29 35 24-23M29 35l-4 11 11 7"/></svg><span>JIWOO</span></div></div>
<a class="contact-email" href="mailto:psskej00@gmail.com" aria-label="{L('박지우에게 이메일 보내기: psskej00@gmail.com','Email Jiwoo at psskej00@gmail.com')}"><span>psskej00@gmail.com</span><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 19 19 5M5 5h14v14"/></svg></a>
<div class="contact-mail-tools"><span>{L('주소를 누르면 메일을 작성할 수 있어요.','Select the address to compose an email.')}</span><button class="copy-email" type="button" data-copy-email="psskej00@gmail.com"><svg class="copy-glyph" viewBox="0 0 20 20" fill="none" aria-hidden="true"><rect x="6" y="6" width="10" height="11" rx="2"/><path d="M12 6V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h1"/></svg><svg class="check-glyph" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="m4 10 4 4 8-8"/></svg><span data-copy-label>{L('이메일 복사','Copy email')}</span></button><span class="copy-status sr-only" role="status"></span></div>
<a class="contact-github" href="https://github.com/jiwoo1105" target="_blank" rel="noopener noreferrer"><span><strong>GitHub</strong><span>@jiwoo1105</span></span><span class="github-cta">{L('코드 살펴보기','Explore the code')} <span aria-hidden="true">↗</span></span></a></div></section>'''
    else:
        p=project
        demo_link=f'<a href="#demo">{L("영상으로 보기","Watch the demo")} ↓</a>' if p.get('showcase') or p.get('etri') or p.get('aligner') else ''
        body=f'<section class="case-header section-wrap"><a href="{home}#work" class="back-link">← {L("모든 프로젝트","All projects")}</a><div class="case-heading-meta"><span>{t(p["category"])}</span><span>{t(p["period"])}</span></div><h1 class="case-title editorial-title">{t(p["title"])}</h1>{capstone_badge(p)}<p class="case-subtitle">{t(p["subtitle"])}</p><div class="case-hero-links">{demo_link}{external(L("프로젝트 코드","Project code"),p["repo"])}<a href="#problem">{L("나의 기여 살펴보기","Explore my contribution")} ↓</a></div></section>'
        if p['slug']=='soccer-analysis': body+=publication(detail=True)
        if p.get('affiliation'):
            body+=f'<div class="case-affiliation section-wrap">{affiliation(p)}</div>'
        if p.get('etri'):
            pass
        elif p.get('aligner'):
            body+=f'<div class="motion-facts section-wrap"><div class="case-summary-panel"><h2>{L("프로젝트 한눈에 보기","At a glance")}</h2><p>{t(p["context"])}</p>'+facts(p)+'</div></div>'
        elif p.get('showcase'):
            body+=showcase(p)
            body+=f'<div class="motion-facts section-wrap"><div class="case-summary-panel"><h2>{L("실험 범위와 나의 역할","Scope & my contribution")}</h2><p>{t(p["context"])}</p>'+facts(p)+'</div></div>'
        else:
            body+='<div class="case-at-a-glance section-wrap"><div>'+media(p,True)+f'</div><div class="case-summary-panel"><h2>{L("프로젝트 한눈에 보기","At a glance")}</h2><p>{t(p["context"])}</p>'+facts(p)+'</div></div>'
        body+=f'<div class="case-layout section-wrap"><nav class="case-nav" aria-label="{L("프로젝트 목차","Case study sections")}"><span>{L("이 프로젝트의 이야기","In this case study")}</span>'+''.join(f'<a href="#{s["id"]}">{t(s["label"])}</a>' for s in p['sections'])+(f'<a href="#sources">{L("코드와 근거","Code & evidence")}</a>' if not p.get('etri') else '')+'</nav><div class="case-content">'
        for s in p['sections']:
            body+=''.join(f'<span class="case-anchor" id="{alias}"></span>' for alias in s.get('aliases', []))
            body+=f'<section class="case-block" id="{s["id"]}"><h2>{t(s["label"])}</h2><div class="case-text"><h3>{t(s["title"])}</h3>'
            if s.get('challenge'):
                body+=f'<dl class="case-framing"><div><dt>{L("무엇이 어려웠나","The challenge")}</dt><dd>{t(s["challenge"])}</dd></div><div><dt>{L("왜 이 방법을 선택했나","Why this approach")}</dt><dd>{t(s["decision"])}</dd></div></dl><h4 class="case-action-title">{L("해결 과정","What I did")}</h4>'
            body+=story(s)
            if s.get('steps'):
                body+='<ol class="process-flow">'+''.join(f'<li><strong>{t(title)}</strong><p>{t(description)}</p></li>' for title,description in s['steps'])+'</ol>'
            if s.get('items'):
                body+='<dl class="contribution-list">'+''.join(f'<div><dt>{t(label)}</dt><dd>{t(value)}</dd></div>' for label,value in s['items'])+'</dl>'
            if s.get('table'):
                table=s['table']
                body+='<div class="case-table-wrap"><table class="case-table"><caption>'+t(table['caption'])+'</caption><thead><tr>'
                body+=''.join(f'<th scope="col">{t(v)}</th>' for v in table['headers'])+'</tr></thead><tbody>'
                for row in table['rows']:
                    body+='<tr><th scope="row">'+t(row[0])+'</th>'+''.join(f'<td>{t(v)}</td>' for v in row[1:])+'</tr>'
                body+='</tbody></table></div>'
            if s.get('gallery'):
                body+='<div class="case-gallery">'+''.join(f'<figure><img src="{asset}{src}" alt="{esc(t(caption))}" loading="lazy"><figcaption>{t(caption)}</figcaption></figure>' for src,caption in s['gallery'])+'</div>'
            if s.get('video'):
                body+=f'<figure class="evidence-figure"><video controls playsinline preload="none" poster="{asset}{s["poster"]}" aria-label="{esc(t(s["caption"]))}"><source src="{asset}{s["video"]}" type="video/mp4"></video><figcaption>{t(s["caption"])}</figcaption></figure>'
            if s.get('details'):
                body+=f'<details class="case-disclosure" id="{s['details'].get('id',s['id']+'-details')}"><summary>{t(s["details"]["label"])}</summary>'+''.join(f'<p>{t(v)}</p>' for v in s['details']['paragraphs'])+'</details>'
            if s.get('stats'):body+=stats(s['stats'])
            if s.get('image'):body+=f'<figure class="evidence-figure {s.get("image_class", "")}"><img src="{asset}{s.get("image_en", s["image"]) if lang=="en" else s["image"]}" alt="{esc(t(s["image_alt"]))}" loading="lazy"><figcaption>{t(s["image_alt"])}</figcaption></figure>'
            if s.get('note'):body+=f'<p class="case-note">{t(s["note"])}</p>'
            body+='</div></section>'
            if p.get('etri') and s['id']=='problem':
                body+=render_etri(lang, asset, etri.STAGES, ROOT)
            if p.get('aligner') and s['id']=='problem':
                body+=render_aligner(lang, asset, aligner.STAGES)
        if not p.get('etri'):
            body+=f'<section class="case-block" id="sources"><h2>{L("코드와 근거","Code & evidence")}</h2><div class="case-text"><h3>{L("구현과 판단의 근거를 함께 남깁니다.","The implementation and the evidence behind it.")}</h3><p>{p["stack"]}</p><div class="case-links">'+''.join(external(label,url) for label,url in p['links'])+f'</div><p class="source-note">{t(p["review_note"]) if p.get("review_note") else L("2026.11.03 검토 · 개인 기여와 팀 성과, 완료한 실험과 진행 중인 연구를 구분했습니다.","Reviewed 3 November 2026 · Personal contributions, team outcomes, completed experiments, and ongoing research are distinguished.")}</p></div></section>'
        body+='</div></div>'
        next_p=PROJECTS[(PROJECTS.index(p)+1)%len(PROJECTS)]
        body+=f'<section class="next-project section-wrap"><a href="{next_p["slug"]}.html"><span>{L("다음 프로젝트","Next project")}</span><h2>{t(next_p["title"])}</h2></a><a href="{next_p["slug"]}.html" aria-label="{esc(t(next_p["title"]))}">↗</a></section>'
    dialogs=''.join(field_video_dialog(p) for p in ([project] if project else PROJECTS) if p.get('field_video'))
    foot=f'</main>{dialogs}<footer class="site-footer section-wrap"><a href="{home}">© 2026 Park Jiwoo</a><span>Curiosity into practice.</span><a href="#main">{L("맨 위로","Back to top")} ↑</a></footer></body></html>\n'
    target=ROOT/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(head+body+foot)

if __name__=='__main__':
    for lang in ['ko','en']:
        render(lang)
        for p in PROJECTS:render(lang,p['slug'])
    print(f'Built {2*(len(PROJECTS)+1)} static pages: Korean and English, {len(PROJECTS)} case studies each.')
