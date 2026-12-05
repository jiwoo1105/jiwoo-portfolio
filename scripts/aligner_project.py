"""Mask-aligner case study: full run first, then each pipeline stage with the HMI and the rig side by side.

Reuses the ETRI stage layout classes (assets/etri.css) so both video-first case studies look alike.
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

    out = (f'<div class="etri-project aligner-project section-wrap"><section id="demo" class="etri-intro" aria-labelledby="aligner-demo-title">'
           f'<div class="etri-section-heading"><h2 id="aligner-demo-title">{L("버튼 한 번, 끝까지 자동으로", "One button, all the way through")}</h2>'
           f'<p>{L("왼쪽은 웹 운전 화면, 오른쪽은 같은 시각의 실제 장비입니다. 2026-12-04 연속 운전을 편집했고, 대기 구간은 1.5–5배속으로 줄였습니다.", "Web HMI on the left, the rig at the same moment on the right. Edited from the 4 December 2026 continuous run; waiting is sped up 1.5–5×.")}</p></div>')
    out += film({'file': 'aligner/full-demo.mp4', 'poster': 'aligner/full-demo.jpg',
                 'label': L('전체 연속 운전 · 약 1분 30초 · 무음', 'Full continuous run · about 1 min 30 s · silent')}, 'aligner-overview')
    out += (f'<p class="etri-intro-note">{L("각 단계는 아래에서 따로 볼 수 있습니다.", "Each stage is shown separately below.")} '
            f'<a href="#pipeline">{L("단계별로 살펴보기", "Explore the stages")} ↓</a></p></section>')
    out += (f'<section class="etri-pipeline" id="pipeline" aria-labelledby="pipeline-title"><div class="etri-section-heading">'
            f'<h2 id="pipeline-title">{L("카세트에서, 마스크 키 아래까지.", "From the cassette to under the mask keys.")}</h2>'
            f'<p>{L("01–04는 이송부, 05–06은 정밀 스테이지의 일입니다. 05가 도는 동안 이송부는 다음 웨이퍼로 01–02를 반복합니다.", "Steps 01–04 belong to the transfer arm, 05–06 to the fine stage. While 05 runs, the arm repeats 01–02 for the next wafer.")}</p></div><ol class="etri-flow">')
    for s in stages:
        out += (f'<li><a href="#stage-{s["id"]}"><span class="etri-step-number">{s["number"]}</span><strong>{e(t(s["short"]))}</strong>'
                f'<span>{e(t(s["title"]))}</span><span class="etri-flow-arrow" aria-hidden="true">→</span></a></li>')
    out += '</ol></section><div class="etri-stages">'
    for s in stages:
        pair = ' etri-media-pair' if len(s['media']) == 2 else ''
        out += (f'<section class="etri-stage" id="stage-{s["id"]}" aria-labelledby="title-{s["id"]}"><header class="etri-stage-heading">'
                f'<span class="etri-step-number">{s["number"]}</span><div><p class="etri-stage-name">{e(t(s["title"]))}</p>'
                f'<h2 id="title-{s["id"]}">{e(t(s["heading"]))}</h2><p class="etri-stage-description">{e(t(s["description"]))}</p></div></header>'
                f'<div class="etri-media-grid{pair}">')
        out += ''.join(film(m, f'video-{s["id"]}-{i}') for i, m in enumerate(s['media']))
        out += '</div></section>'
    return out + '</div></div>'
