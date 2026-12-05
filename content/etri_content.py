"""ETRI project copy and stage media, in Korean and English."""

PROJECT = {'slug': 'etri-music',
 'etri': True,
 'card_title': {'ko': '비정형 동영상 기반 모션 데이터셋 구축', 'en': 'Motion Dataset Construction from Unstructured Video'},
 'title': {'ko': '비정형 동영상 기반 생성형 모션 학습 데이터셋 전처리 및 자동 어노테이션 파이프라인 구축', 'en': 'Preprocessing and Automatic Annotation Pipeline for Generative Motion Training Datasets from Unstructured Video'},
 'category': {'ko': '영상 이해와 데이터 구축', 'en': 'Video understanding & dataset construction'},
 'team': {'ko': 'AIV Lab · 공연 모션 데이터 연구', 'en': 'AIV Lab · Performance motion research'},
 'period': {'ko': '2026 · 데이터셋 구축 완료', 'en': '2026 · Dataset delivered'},
 'subtitle': {'ko': '긴 공연 영상에서 필요한 구간을 찾고, 사람의 움직임과 설명을 하나의 데이터셋으로 연결했습니다.',
              'en': 'Finding performance intervals in long videos and connecting human motion with '
                    'structured descriptions.'},
 'desc': {'ko': 'ETRI 연구과제: 공연 구간 탐색부터 인물 추적, 모션 보완, 클립 선택과 어노테이션까지 실제 영상으로 보는 데이터셋 구축 과정.',
          'en': 'An ETRI research project: explore performance grounding, tracking, motion refinement, clip '
                'selection and annotation through actual video outputs.'},
 'role': {'ko': '전체 파이프라인 구현',
          'en': 'End-to-end pipeline implementation'},
 'context': {'ko': 'AIV Lab / ETRI 연구과제', 'en': 'AIV Lab / ETRI research project'},
 'affiliation': {'logo': 'brands/etri.svg',
                 'alt': 'ETRI 한국전자통신연구원',
                 'label': {'ko': 'ETRI 연구과제', 'en': 'ETRI research project'},
                 'kind': 'etri'},
 'stack': 'Python / PyTorch / PHALP / HMR 2.0 / SMPL / FFmpeg',
 'repo': 'https://github.com/jiwoo1105/ETRI_music',
 'video': 'etri/overview.mp4',
 'poster': 'etri/overview.jpg',
 'caption': {'ko': '전체 파이프라인 시연 · 10초', 'en': 'Full pipeline overview · 10 seconds'},
 'facts': [({'ko': '입력', 'en': 'Input'},
            {'ko': 'DMZ 공연 영상과 유튜브 공연 영상 5편',
             'en': 'DMZ concert footage and five YouTube performance videos'},
            False),
           ({'ko': '최종 출력', 'en': 'Outputs'},
            {'ko': '클립 영상 + SMPL 메쉬 + 모션 NPZ + 어노테이션 JSON',
             'en': 'Video + SMPL mesh + motion NPZ + annotation JSON'},
            False)],
 'sections': [{'id': 'problem',
 'label': {'ko': '프로젝트 소개', 'en': 'Project overview'},
 'title': {'ko': '영상 속 사람의 움직임을 AI가 배울 수 있는 데이터로 바꿉니다.',
           'en': 'Turning human movement in video into data that AI can learn from.'},
 'paragraphs': [{'ko': '사람의 동작을 생성하는 AI를 연구하려면, 움직임 자체와 그 움직임을 설명하는 문장이 연결된 학습 데이터가 필요합니다. 공연 영상에는 다양한 동작이 '
                       '담겨 있지만, 영상 파일만으로는 사람별 움직임이나 동작이 이어지는 구간을 바로 학습에 활용하기 어렵습니다.',
                 'en': 'Research on AI that generates human motion needs training data pairing movement with '
                       'descriptions. Performance videos contain varied movements, but raw video alone does '
                       'not provide usable person-level motion or continuous motion intervals.'},
                {'ko': '이 ETRI 연구과제는 일반 공연 영상에서 필요한 구간을 찾고, 사람의 움직임을 3D 모션으로 추출한 뒤 설명을 붙여 학습용 데이터셋으로 만드는 것을 '
                       '목표로 했습니다. 이미 촬영된 영상을 재활용하고 반복적인 구간 탐색과 데이터 정리 작업을 자동화해, 모션 생성 모델 연구에 활용할 데이터 기반을 '
                       '마련하는 데 의미가 있습니다.',
                 'en': 'This ETRI research project aimed to find relevant intervals in ordinary performance '
                       'footage, extract human movement as 3D motion and attach descriptions to form a '
                       'training dataset. Reusing recorded footage and automating repeated selection and '
                       'organization tasks creates a data foundation for motion-generation research.'},
                {'ko': '저는 공연 구간 탐색부터 인물 추적, 모션 보완, 클립 선택과 어노테이션까지 전체 파이프라인을 구현했습니다. 영상과 움직임, 설명이 같은 구간을 '
                       '가리키도록 연결하고 검수했으며, 아래에서 단계별 실제 결과를 확인할 수 있습니다.',
                 'en': 'I implemented the end-to-end pipeline, from performance grounding and tracking to '
                       'motion refinement, clip selection and annotation. I connected and checked video, '
                       'motion and descriptions against the same intervals. The viewer below presents actual '
                       'stage outputs.'}]},
 {'id': 'grounding-challenge',
 'label': {'ko': '난제 1 · 긴 영상에서 실제 공연 구간 찾기', 'en': 'Challenge 1 · Finding performances in long videos'},
 'title': {'ko': '음악이 나온다고 모두 공연 장면일까?', 'en': 'Does music always mean a performance is happening?'},
 'paragraphs': [{'ko': '① inaVAMOS로 음악 후보 찾기 — 영상의 소리를 분석해 음악으로 분류된 시간 구간을 추출했습니다. 길이 조건과 가까운 구간을 합치는 규칙을 '
                       '적용해, 다음 단계에서 확인할 후보를 만들었습니다.',
                 'en': '1. Find music candidates with inaVAMOS — Audio is segmented into labeled intervals. '
                       'Music intervals are filtered by duration and nearby candidates are merged for visual '
                       'review.'},
                {'ko': '② SigLIP2로 공연 장면 확인하기 — 각 후보에서 뽑은 프레임을 “가수나 댄서가 공연 중인 무대”와 “비어 있거나 어두운 무대”라는 설명과 '
                       '비교했습니다. SigLIP2는 이미지와 문장의 유사도를 계산하며, 공연 중인 무대 쪽 점수가 높은 프레임이 과반인 후보를 남겼습니다.',
                 'en': '2. Check performance scenes with SigLIP2 — Sampled frames are compared with '
                       'descriptions of singers or dancers performing and of empty or dark stages. SigLIP2 '
                       'scores image–text similarity; candidates are retained when a majority of sampled '
                       'frames favor the performance descriptions.'},
                {'ko': '③ 결과를 공연 구간으로 묶기 — 무대 확인을 통과한 구간 중 시간 간격이 설정한 기준 이내인 구간을 합쳤습니다. 이렇게 정리한 시작과 끝을 인물 '
                       '추적과 모션 추출의 공통 기준으로 사용해, 긴 영상 전체 대신 공연 구간을 후속 처리하도록 연결했습니다.',
                 'en': '3. Group the results into performance intervals — Valid intervals are merged when '
                       'the gap is within the configured threshold. Their start and end times become the '
                       'shared reference for tracking and motion extraction, focusing downstream processing '
                       'on performances.'}],
 'challenge': {'ko': '음악 검출의 시작과 끝이 실제 공연의 시작과 끝을 그대로 보장하지 않습니다. 검출 구간이 나뉘거나, 음악이 있어도 공연 장면이 아닌 후보가 포함될 수 '
                     '있습니다.',
               'en': 'Music boundaries do not necessarily match performance boundaries. Detections can '
                     'fragment, and music can occur outside a performance scene.'},
 'decision': {'ko': '소리를 분석하는 inaVAMOS와 이미지와 문장을 비교하는 SigLIP2를 결합했습니다. inaVAMOS로 음악이 있는 후보를 좁히고, SigLIP2로 실제 '
                    '공연 장면인지 한 번 더 확인해 소리만으로 판단하는 한계를 보완했습니다.',
              'en': 'I combined inaVAMOS for audio segmentation with SigLIP2 for image–text comparison. '
                    'inaVAMOS narrows the search to music intervals, while SigLIP2 checks for performance '
                    'scenes rather than relying on sound alone.'}},
 {'id': 'motion-challenge',
 'label': {'ko': '난제 2 · 모션의 연속성과 품질', 'en': 'Challenge 2 · Motion continuity'},
 'title': {'ko': '사람이 가려지거나 자세가 떨릴 때, 어디까지 보완할까?',
           'en': 'How far should missing or jittery motion be corrected?'},
 'paragraphs': [{'ko': '① PHALP와 HMR 2.0으로 사람별 자세 연결 — PHALP가 프레임 사이의 인물을 추적해 ID를 유지하고, HMR 2.0이 영상 속 사람의 3D '
                       '자세와 체형을 추정합니다. 결과는 SMPL 인체 모델의 파라미터로 다뤄, 같은 사람의 움직임을 시간 순서대로 연결했습니다.',
                 'en': '1. Connect person-level poses with PHALP and HMR 2.0 — PHALP associates people '
                       'across frames, while HMR 2.0 estimates 3D pose and body shape. SMPL parameters '
                       'represent each person’s motion over time.'},
                {'ko': '② 짧은 누락은 SLERP로 보완 — 누락 전후가 같은 인물인지, 자세나 위치가 크게 바뀌지 않았는지 확인한 뒤 보완 가능한 구간만 선택했습니다. 관절 '
                       '회전은 SLERP라는 회전 보간으로 앞뒤 자세를 연결하고, 렌더링 카메라 값은 선형 보간했습니다. 장면 전환이나 긴 누락은 보완 대상에서 제외했습니다.',
                 'en': '2. Fill eligible short gaps with SLERP — Identity, pose and position changes are '
                       'checked before completion. SLERP interpolates joint rotations between endpoint '
                       'poses, while rendering-camera values are linearly interpolated. Shot changes and '
                       'long gaps are excluded.'},
                {'ko': '③ Butterworth 필터로 자세의 떨림 완화 — 선택한 클립 안에서 사람별 관절 회전을 쿼터니언으로 변환하고 부호를 맞춘 뒤, '
                       'Butterworth 저역통과 필터를 앞뒤 방향으로 적용했습니다. 빠르게 튀는 변화를 줄인 뒤 회전값을 다시 정규화했습니다. 체형은 사람별 중앙값으로 '
                       '고정해 프레임마다 몸의 형태가 달라지는 현상을 줄였습니다.',
                 'en': '3. Reduce jitter with a Butterworth filter — Within each selected clip, joint '
                       'rotations are converted to sign-aligned quaternions and filtered forward and '
                       'backward with a Butterworth low-pass filter, then normalized. Body shape is fixed to '
                       'each person’s median estimate to reduce frame-to-frame shape variation.'},
                {'ko': '④ 전후 결과 확인 — 같은 프레임의 메쉬를 나란히 비교하고, 움직임의 급격한 변화를 나타내는 Jerk로 결과를 점검했습니다. 아래 단계별 영상의 '
                       'Fill과 Smoothing에서 보완 전후 차이를 확인할 수 있습니다.',
                 'en': '4. Inspect the result — Frame-aligned mesh comparisons and Jerk, a measure of abrupt '
                       'motion changes, are used to review outputs. The stage viewer’s Fill and Smoothing '
                       'videos show before-and-after results.'}],
 'challenge': {'ko': '여러 사람이 겹치는 공연에서는 포즈가 일시적으로 누락되거나 흔들립니다. 모든 누락을 채우면 잘못된 모션까지 데이터에 포함될 수 있습니다.',
               'en': 'Overlapping performers cause gaps and jitter. Filling every gap can introduce '
                     'incorrect motion.'},
 'decision': {'ko': 'PHALP와 HMR 2.0으로 인물별 3D 자세를 얻은 뒤, 짧은 누락에는 SLERP 보간을, 프레임마다 흔들리는 자세에는 Butterworth 필터를 '
                    '적용했습니다. 누락을 채우는 작업과 떨림을 줄이는 작업을 분리해 각각의 원인에 맞게 처리했습니다.',
              'en': 'PHALP and HMR 2.0 provide person-level 3D poses. SLERP interpolation fills eligible '
                    'short gaps, while a Butterworth filter reduces frame-to-frame jitter. Gap completion '
                    'and smoothing address separate problems.'}},
 {'id': 'learning',
  'label': {'ko': '결과와 배운 점', 'en': 'Results & learning'},
  'title': {'ko': '모델을 연결하는 것에서, 사용할 수 있는 데이터를 만드는 것으로.',
            'en': 'From connecting models to producing usable data.'},
  'paragraphs': [{'ko': '공연 구간 탐색부터 모션 처리, 어노테이션과 최종 데이터셋 묶음까지 연결했습니다. 각 단계의 중간 결과와 최종 JSON을 함께 확인할 수 있는 시연도 '
                        '제작했습니다.',
                  'en': 'The pipeline connects performance grounding, motion processing, annotation and '
                        'dataset packaging, with a demonstration of intermediate outputs and final JSON.'},
                 {'ko': '이 과정에서 중요한 것은 단계별 모델 출력뿐 아니라 다음 단계로 넘길 기준이라는 점을 배웠습니다. 음악 검출과 공연 구간, 화면 속 인원과 클립의 '
                        'SMPL 인원처럼 서로 다른 단위를 먼저 정의해야 결과를 일관되게 연결할 수 있었습니다.',
                  'en': 'A key lesson was that handoff criteria matter as much as individual model outputs. '
                        'Distinguishing music intervals from performances and visible people from clip-level '
                        'SMPL tracks made the outputs consistent.'},
                 {'ko': '또한 데이터 확보량과 품질을 함께 봐야 했습니다. 무조건 보완하거나 평가 수치를 채우기보다 제외 조건과 평가 불가 사유를 명시하는 것이 결과를 '
                        '검토하고 다시 사용할 수 있게 만드는 데 중요했습니다.',
                  'en': 'Dataset yield must be considered alongside quality. Explicit exclusion criteria and '
                        'unavailable-metric reasons make results reviewable and reusable.'}]}],
 'links': [({'ko': '파이프라인 코드와 실행 안내', 'en': 'Pipeline code and setup'},
            'https://github.com/jiwoo1105/ETRI_music')],
 'review_note': {'ko': '2026.12.06 구성 · G010의 실제 출력과 최종 어노테이션을 웹용으로 편집했습니다.',
                 'en': 'Prepared 6 December 2026 · Edited from actual G010 outputs and final annotations for '
                       'web playback.'}}

SUMMARY = {'ko': '공연 구간 탐색부터 모션 보완과 어노테이션까지.<br>영상 속 움직임을 검수 가능한 데이터로 만듭니다.', 'en': 'From performance grounding to motion refinement and annotation.<br>Turning movement into inspectable data.'}

STAGES = [{'id': 'grounding',
  'number': '01',
  'title': 'Performance temporal grounding',
  'heading': {'ko': '공연하는 구간만 찾습니다.', 'en': 'Find the performance intervals.'},
  'description': {'ko': '약 99분의 DMZ 영상에서 찾은 16개 공연 구간을 시간축에 표시했습니다. 이후 시연은 G010 구간을 중심으로 보여줍니다.',
                  'en': 'The timeline marks 16 detected performance intervals in the approximately 99-minute '
                        'DMZ video. The following demonstrations focus on G010.'},
  'media': [{'file': 'etri/grounding.mp4',
             'poster': 'etri/grounding.jpg',
             'label': {'ko': '공연 구간과 G010 위치', 'en': 'Performance timeline and G010'}}]},
 {'id': 'roi',
  'number': '02',
  'title': 'Performer ROI cropping',
  'heading': {'ko': '공연자가 있는 영역에 집중합니다.', 'en': 'Focus on the performers.'},
  'description': {'ko': '무대 전체에서 공연자가 있는 영역을 잘라 다음 단계의 입력으로 사용합니다. 원본과 ROI 영상을 비교하면 분석 대상이 어떻게 좁혀지는지 볼 수 '
                        '있습니다.',
                  'en': 'A region around the performers becomes the input to the next stage. Compare the '
                        'original and cropped video to see which area is analyzed.'},
  'media': [{'file': 'etri/original.mp4',
             'poster': 'etri/original.jpg',
             'label': {'ko': '원본 영상', 'en': 'Original video'}},
            {'file': 'etri/roi.mp4',
             'poster': 'etri/roi.jpg',
             'label': {'ko': '공연자 영역', 'en': 'Performer region'}}]},
 {'id': 'tracking',
  'number': '03',
  'title': 'Pose estimation & tracking',
  'heading': {'ko': '사람별 ID와 3D 자세를 연결합니다.', 'en': 'Connect each person’s identity and 3D pose.'},
  'description': {'ko': '경계 상자와 ID로 공연자를 추적하고, SMPL이라는 3D 인체 모델을 영상 위에 겹쳐 자세를 확인합니다. 여러 사람이 동시에 등장하는 장면의 실제 '
                        '출력입니다.',
                  'en': 'Bounding boxes and IDs track performers. SMPL, a 3D human-body model, is overlaid '
                        'on the footage to inspect their poses. These are actual outputs from a multi-person '
                        'scene.'},
  'media': [{'file': 'etri/tracking.mp4',
             'poster': 'etri/tracking.jpg',
             'label': {'ko': '인물 ID 추적', 'en': 'Person ID tracking'}},
            {'file': 'etri/mesh.mp4',
             'poster': 'etri/mesh.jpg',
             'label': {'ko': '3D 인체 메쉬', 'en': '3D body mesh'}}]},
 {'id': 'refinement',
  'number': '04',
  'title': 'Temporal refinement',
  'heading': {'ko': '짧은 누락을 보완하고 떨림을 줄입니다.', 'en': 'Fill short gaps and reduce jitter.'},
  'description': {'ko': '같은 인물의 관측 사이에 생긴 짧은 누락은 조건을 만족할 때 보완합니다. 스무딩은 시간에 따른 자세 변화를 부드럽게 만듭니다. Fill과 '
                        'Smoothing 영상을 전후 비교로 확인할 수 있습니다.',
                  'en': 'Short gaps between observations of the same person are filled only when the '
                        'validity conditions are met. Smoothing reduces abrupt temporal changes. Both videos '
                        'compare before and after.'},
  'media': [{'file': 'etri/fill.mp4',
             'poster': 'etri/fill.jpg',
             'label': {'ko': 'Fill 전후 비교', 'en': 'Before and after Fill'}},
            {'file': 'etri/smoothing.mp4',
             'poster': 'etri/smoothing.jpg',
             'label': {'ko': 'Smoothing 전후 비교 · 0.5배속', 'en': 'Before and after smoothing · 0.5×'}}]},
 {'id': 'cleaning',
  'number': '05',
  'title': 'Data cleaning',
  'heading': {'ko': '사용할 수 있는 구간을 클립으로 나눕니다.', 'en': 'Select usable intervals as clips.'},
  'description': {'ko': '모션이 이어지는 구간과 유효한 인물을 기준으로 클립을 선택합니다. G010에서 선택된 클립의 최종 메쉬 영상입니다. 각 클립의 SMPL 인원수는 해당 '
                        '클립에 포함된 모션 인원수입니다.',
                  'en': 'Clips are selected using motion continuity and valid person tracks. These are final '
                        'mesh videos of selected G010 clips. The SMPL performer count refers to the motion '
                        'tracks included in each clip.'},
  'media': [{'file': 'etri/clips.mp4',
             'poster': 'etri/clips.jpg',
             'label': {'ko': '선택된 SMPL 클립 일부', 'en': 'Selected SMPL clips'}}]},
 {'id': 'annotation',
  'number': '06',
  'title': 'Annotation generation',
  'heading': {'ko': '모션에 검색 가능한 설명을 붙입니다.', 'en': 'Attach searchable descriptions to motion.'},
  'description': {'ko': '공연 단위의 장르와 성별 구성, 클립 단위의 SMPL 인원수를 연결해 JSON과 설명 문장을 만듭니다. 아래 두 예시는 실제 최종 JSON에서 '
                        '가져왔습니다.',
                  'en': 'Performance-level genre and gender labels are combined with each clip’s SMPL '
                        'performer count to produce JSON and captions. Both examples below are taken from '
                        'final annotation files.'},
  'media': [{'file': 'etri/annotation.mp4',
             'poster': 'etri/annotation.jpg',
             'label': {'ko': '최종 JSON 확인', 'en': 'Inspecting final JSON'}}]}]
