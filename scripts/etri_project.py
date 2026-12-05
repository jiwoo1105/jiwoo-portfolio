"""ETRI video-first project sections with native video controls."""
import html
import json
from pathlib import Path


def render_etri(lang, asset, stages, root):
    def t(v):
        return v[lang] if isinstance(v, dict) else v
    def L(ko, en):
        return ko if lang == 'ko' else en
    def e(v):
        return html.escape(str(v), quote=True)
    def video(file, poster, label, ident):
        return f'<figure class="etri-film"><video id="{ident}" controls playsinline preload="none" poster="{asset}{poster}" aria-label="{e(label)}"><source src="{asset}{file}" type="video/mp4"><a href="{asset}{file}">{L("영상 파일 열기", "Open video file")}</a></video><figcaption>{e(label)}<a href="{asset}{file}" target="_blank" rel="noopener">{L("크게 보기", "Open video")} ↗</a></figcaption></figure>'

    out=f'<div class="etri-project section-wrap"><section id="demo" class="etri-intro" aria-labelledby="etri-demo-title"><div class="etri-section-heading"><h2 id="etri-demo-title">{L("10초로 보는 전체 파이프라인", "The pipeline in ten seconds")}</h2><p>{L("공연 영상이 모션과 설명으로 바뀌는 과정을 한 화면에서 살펴보세요.", "See how performance footage becomes motion and descriptions, in one view.")}</p></div>'
    out+=video('etri/overview.mp4','etri/overview.jpg',L('전체 처리 흐름 · 10초 · 무음','Full pipeline · 10 seconds · silent'),'etri-overview')
    out+=f'<p class="etri-intro-note">{L("각 단계는 아래에서 더 큰 영상으로 확인할 수 있습니다.", "Explore each stage in a larger video below.")} <a href="#pipeline">{L("단계별로 살펴보기", "Explore the stages")} ↓</a></p></section>'
    out+=f'<section class="etri-pipeline" id="pipeline" aria-labelledby="pipeline-title"><div class="etri-section-heading"><h2 id="pipeline-title">{L("긴 영상에서, 사용할 수 있는 데이터까지.", "From a long video to usable data.")}</h2><p>{L("단계를 누르면 설명과 실제 결과 영상으로 이동합니다.", "Choose a stage to see its explanation and actual outputs.")}</p></div><ol class="etri-flow">'
    short=[L('공연 구간 찾기','Find intervals'),L('공연자 영역 추출','Crop the region'),L('사람과 자세 추적','Track people & poses'),L('누락과 떨림 보정','Refine motion'),L('유효한 클립 선택','Select valid clips'),L('설명과 정보 생성','Attach annotations')]
    for s,desc in zip(stages,short):
        out+=f'<li><a href="#stage-{s["id"]}"><span class="etri-step-number">{s["number"]}</span><strong>{e(desc)}</strong><span>{e(s["title"])}</span><span class="etri-flow-arrow" aria-hidden="true">→</span></a></li>'
    out+='</ol></section><div class="etri-stages">'
    for s in stages:
        out+=f'<section class="etri-stage" id="stage-{s["id"]}" aria-labelledby="title-{s["id"]}"><header class="etri-stage-heading"><span class="etri-step-number">{s["number"]}</span><div><p class="etri-stage-name">{e(s["title"])}</p><h2 id="title-{s["id"]}">{e(t(s["heading"]))}</h2><p class="etri-stage-description">{e(t(s["description"]))}</p></div></header><div class="etri-media-grid {"etri-media-pair" if len(s["media"])==2 else ""}">'
        for i,m in enumerate(s['media']):
            out+=video(m['file'],m['poster'],t(m['label']),f'video-{s["id"]}-{i}')
        out+='</div>'
        if s['id']=='refinement':
            out+=f'<p class="etri-note">{L("Fill: 왼쪽은 보완 전, 오른쪽 초록색 메쉬는 보완된 프레임입니다. Smoothing: 같은 프레임의 전후 결과를 0.5배속으로 비교합니다.", "Fill: before on the left, completed frames in green on the right. Smoothing: frame-aligned before/after comparison at half speed.")}</p>'
        if s['id']=='annotation':
            out+='<div class="etri-annotations">'
            for name in ['G010_clip_011','G010_clip_012']:
                a=json.loads((root/'assets/etri'/f'{name}.json').read_text())
                labels=a['labels'];perf=labels['performance'];clip=labels['clip']
                out+=f'<article class="etri-annotation"><h3>{name}</h3><dl><div><dt>{L("성별 구성", "Gender label")}</dt><dd>{e(perf["gender"])}</dd></div><div><dt>{L("음악 장르", "Music genre")}</dt><dd>{e(perf["genre"])}</dd></div><div><dt>{L("SMPL 인원수", "SMPL performers")}</dt><dd>{clip["num_performers"]}{L("명", "")}</dd></div></dl><span class="etri-caption-arrow" aria-hidden="true">↓</span><blockquote lang="en">{e(a["captions"][0])}</blockquote><details><summary>{L("실제 JSON 펼쳐보기", "View the actual JSON")}</summary><pre><code>{e(json.dumps(a,indent=2,ensure_ascii=False))}</code></pre></details></article>'
            out+='</div>'
        out+='</section>'
    out+='</div>'
    out+=f'<section class="etri-delivery" id="dataset" aria-labelledby="dataset-title"><div class="etri-section-heading"><h2 id="dataset-title">{L("한 클립, 네 가지 결과물.", "One clip, four connected files.")}</h2><p>{L("같은 구간의 영상과 모션, 설명을 하나의 폴더에 묶습니다.", "Video, motion and descriptions for the same interval are stored together.")}</p></div><div class="etri-file-list">'
    for file,ko,en in [('video.mp4','선택된 원본 영상 클립','Selected source video'),('smpl_mesh.mp4','3D 인체 메쉬를 겹친 확인용 영상','Video with the 3D body mesh overlay'),('motion.npz','클립에 대응하는 SMPL 모션 데이터','SMPL motion data for the clip'),('annotation.json','시간, 인원수, 장르와 설명','Timing, performer count, genre and captions')]:
        out+=f'<div><code>{file}</code><p>{L(ko,en)}</p></div>'
    out+='</div></section></div>'
    return out
