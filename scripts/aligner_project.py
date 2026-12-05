"""Mask-aligner case study: a tabbed stage viewer like the ETRI page (assets/etri.js).

The first tab plays the whole continuous run; tabs 01-06 show each stage with the HMI and the rig
side by side. Rendered right after the project introduction section.
"""
import html


def render_aligner(lang, asset, stages):
    def t(v):
        return v[lang] if isinstance(v, dict) else v

    def L(ko, en):
        return ko if lang == 'ko' else en

    def e(v):
        return html.escape(str(v), quote=True)

    def film(m, ident):
        label = t(m['label'])
        if m.get('image'):
            return (f'<figure class="etri-film aligner-still"><a href="{asset}{m["image"]}" target="_blank" rel="noopener">'
                    f'<img src="{asset}{m["image"]}" alt="{e(label)}" loading="lazy"></a><figcaption>{e(label)}'
                    f'<a href="{asset}{m["image"]}" target="_blank" rel="noopener">{L("크게 보기", "Open image")} ↗</a></figcaption></figure>')
        return (f'<figure class="etri-film"><video id="{ident}" controls playsinline preload="none" poster="{asset}{m["poster"]}" '
                f'aria-label="{e(label)}"><source src="{asset}{m["file"]}" type="video/mp4"><a href="{asset}{m["file"]}">'
                f'{L("영상 파일 열기", "Open video file")}</a></video><figcaption>{e(label)}<a href="{asset}{m["file"]}" '
                f'target="_blank" rel="noopener">{L("크게 보기", "Open video")} ↗</a></figcaption></figure>')

    overview = {'id': 'overview', 'number': '↔', 'short': L('전체 보기', 'Full run'),
                'title': L('전체 연속 운전', 'Full continuous run'),
                'heading': L('버튼 한 번, 끝까지 자동으로.', 'One button, all the way through.'),
                'description': L('왼쪽은 웹 운전 화면, 오른쪽은 같은 시각의 실제 장비입니다. 2026-12-04 연속 운전을 편집했고 대기 구간은 1.5–5배속으로 줄였습니다. '
                                 '05가 도는 동안 이송부는 다음 웨이퍼로 01–02를 반복합니다.',
                                 'Web HMI on the left, the rig at the same moment on the right, edited from the 4 December 2026 run with waiting sped '
                                 'up 1.5–5×. While 05 runs, the arm repeats 01–02 for the next wafer.'),
                'media': [{'file': 'aligner/full-demo.mp4', 'poster': 'aligner/full-demo.jpg',
                           'label': L('전체 연속 운전 · 약 1분 30초 · 무음', 'Full continuous run · about 1 min 30 s · silent')}]}
    tabs = [overview, *stages]

    out = (f'<div class="etri-project aligner-project section-wrap"><section class="etri-pipeline" id="demo" aria-labelledby="pipeline-title">'
           f'<div class="etri-section-heading"><h2 id="pipeline-title">{L("단계별로 살펴보는 자동 정렬 과정", "Explore the alignment pipeline")}</h2>'
           f'<p>{L("단계를 선택해 운전 화면과 실제 장비의 같은 순간을 확인하세요. 01–04는 이송부, 05–06은 정밀 스테이지의 일입니다.", "Select a stage to see the HMI and the rig at the same moment. Steps 01–04 belong to the transfer arm, 05–06 to the fine stage.")}</p></div>'
           f'<div id="pipeline"></div><ol class="etri-flow">')
    for s in tabs:
        out += (f'<li><a href="#stage-{s["id"]}"><span class="etri-step-number">{s["number"]}</span><strong>{e(t(s["short"]))}</strong>'
                f'<span>{e(t(s["title"]))}</span><span class="etri-flow-arrow" aria-hidden="true">→</span></a></li>')
    out += '</ol></section><div class="etri-stages">'
    for s in tabs:
        pair = ' etri-media-pair' if len(s['media']) == 2 else ''
        out += (f'<section class="etri-stage" id="stage-{s["id"]}" aria-labelledby="title-{s["id"]}"><header class="etri-stage-heading">'
                f'<span class="etri-step-number">{s["number"]}</span><div><p class="etri-stage-name">{e(t(s["title"]))}</p>'
                f'<h2 id="title-{s["id"]}">{e(t(s["heading"]))}</h2><p class="etri-stage-description">{e(t(s["description"]))}</p></div></header>'
                f'<div class="etri-media-grid{pair}">')
        out += ''.join(film(m, f'video-{s["id"]}-{i}') for i, m in enumerate(s['media']))
        out += '</div></section>'
    return out + f'</div><script src="{asset}etri.js" defer></script></div>'
