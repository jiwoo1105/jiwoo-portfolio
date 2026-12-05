"""Mask aligner (capstone) copy and stage media, in Korean and English.

Sources: dku-signal/mask-aligner-vision (README, docs/station.md, commit history), the 2026-12-04 rig
run (screen recording + simultaneous rig footage), and the award certificate dated 2026-12-03.
Personal work = commits by Jiwoo (station pipeline, transfer automation, prealign); the fine-alignment
detector and tracker are teammates' work and are labelled as team work.
"""

REPO = 'https://github.com/dku-signal/mask-aligner-vision'

AWARD = {'ko': '은상', 'en': 'Silver Award',
         'issuer': {'ko': '단국대학교 공과대학', 'en': 'Dankook University College of Engineering'},
         'event': {'ko': '2026 캡스톤디자인(종합설계) 경진대회', 'en': '2026 Capstone Design Competition'}}

SUMMARY = {'ko': '버튼 한 번으로 FOUP 인출부터 정밀 정렬까지. 한 장을 정렬하는 동안 다음 웨이퍼를 미리 준비합니다.',
           'en': 'One button from cassette pickup to fine alignment, preparing the next wafer while the '
                 'current one is aligned.'}

PROJECT = {'slug': 'mask-aligner',
 'aligner': True,
 'title': {'ko': 'AI 비전 기반 통합 노광공정 시스템', 'en': 'AI vision-based integrated lithography system'},
 'category': {'ko': '비전·제어 · 캡스톤디자인', 'en': 'Vision & control · Capstone design'},
 'team': {'ko': 'autoalign 7인 팀 · 캡스톤디자인', 'en': 'Team autoalign (7) · Capstone design'},
 'period': {'ko': '2026.10–2026.12 · 완료', 'en': 'Oct–Dec 2026 · Completed'},
 'subtitle': {'ko': '웨이퍼를 꺼내 각도를 맞추고 마스크 키 아래에서 정렬하는 과정을, 사람 손 없이 연속으로 돌아가게 만들었습니다.',
              'en': 'Making wafer pickup, angle correction and alignment under the mask keys run '
                    'continuously without a human in the loop.'},
 'desc': {'ko': '마스크 얼라이너 캡스톤: FOUP 인출 → 프리얼라인 각도 측정 → 이송 중 θ 회전 → YOLO 키 검출·추적 기반 정밀 얼라인을 '
                '한 보드로 연속 운전합니다.',
          'en': 'A mask-aligner capstone: cassette pickup, prealign angle measurement, rotation in transit '
                'and YOLO-based fine alignment, run continuously on one controller board.'},
 'role': {'ko': '연속 운전 파이프라인, 이송 자동화, 프리얼라인 각도 측정',
          'en': 'Continuous-run pipeline, transfer automation and prealign angle measurement'},
 'role_items': [({'ko': '연속 운전', 'en': 'Continuous run'},
                 {'ko': '이송·정밀 얼라인을 한 프로그램·한 보드로 통합',
                  'en': 'Transfer and fine alignment in one program on one board'}),
                ({'ko': '이송 자동화', 'en': 'Transfer'},
                 {'ko': '14단계 시퀀스 · 패널 · Mega 펌웨어', 'en': '14-step sequence · panel · Mega firmware'}),
                ({'ko': '프리얼라인', 'en': 'Prealign'},
                 {'ko': '두 키 각도 측정 · 180° 판별', 'en': 'Two-key angle measurement · 180° check'})],
 'context': {'ko': '단국대학교 캡스톤디자인 / 융합반도체공학전공 · 소프트웨어학과 협업',
             'en': 'Dankook University capstone / Semiconductor engineering × Software'},
 'stack': 'Python / OpenCV / Ultralytics YOLO / SAM 2.1 / Arduino Mega 2560 / pySerial',
 'display_stack': 'Python / OpenCV / YOLO / SAM2 / Arduino Mega',
 'repo': REPO,
 'video': 'aligner/highlight.mp4',
 'poster': 'aligner/highlight.jpg',
 'caption': {'ko': 'FOUP 인출부터 다음 장 투입까지 하이라이트 · 왼쪽 운전 화면, 오른쪽 같은 시각 실제 장비', 'en': 'Highlights from cassette pickup to the next wafer · HMI (left), the rig at the same moment (right)'},
 # Home card: the award is already shown as a badge, so only the result row.
 'card_facts': [({'ko': '결과', 'en': 'Result'},
                 {'ko': '웨이퍼 4장 연속 정렬 · 최종 중심 오차 1.04–1.55 px',
                  'en': 'Four wafers aligned in a row · final centre error 1.04–1.55 px'},
                 False)],
 'facts': [({'ko': '수상', 'en': 'Award'},
            {'ko': '2026 캡스톤디자인 경진대회 은상 · 팀 성과', 'en': '2026 Capstone Design Competition, Silver · Team award'},
            True),
           ({'ko': '결과', 'en': 'Result'},
            {'ko': '웨이퍼 4장 연속 정렬 · 최종 중심 오차 1.04–1.55 px',
             'en': 'Four wafers aligned in a row · final centre error 1.04–1.55 px'},
            False)],
 'sections': [{'id': 'problem',
               'label': {'ko': '프로젝트 소개', 'en': 'About the project'},
               'title': {'ko': '웨이퍼를 꺼내 마스크 키에 맞추기까지, 사람 손 없이 이어지게.',
                         'en': 'From the cassette to the mask keys, without a human in the loop.'},
               'paragraphs': [{'ko': '노광 공정에서 마스크 얼라이너는 고정된 마스크의 기준 키에 웨이퍼의 키를 맞추는 장비입니다. 키 하나가 20px 남짓으로 작고, '
                                     '정렬이 끝나갈수록 두 키가 겹쳐 서로를 가리기 때문에, 사람이 현미경을 보며 맞추는 일을 카메라와 모터로 옮기는 것이 '
                                     '쉽지 않습니다.',
                               'en': 'A mask aligner matches a wafer’s keys to the reference keys of a fixed mask. '
                                     'Each key is only about 20 px wide, and the keys overlap and hide each other '
                                     'as alignment nears its end, so moving this manual microscope work to '
                                     'cameras and motors is hard.'},
                              {'ko': '융합반도체공학전공과 소프트웨어학과 7인 팀이 이송부(레일·Z·전자석), 프리얼라인 카메라, 정밀 스테이지와 정밀 카메라를 '
                                     '갖춘 장비를 직접 만들고, FOUP 인출부터 각도 보정, 정밀 정렬까지를 버튼 한 번으로 연속 운전하는 것을 목표로 했습니다. '
                                     '한 장을 정렬하는 동안 다음 웨이퍼를 미리 준비해 대기 시간을 줄이는 데 의미가 있습니다.',
                               'en': 'A seven-person team from semiconductor engineering and software built the rig '
                                     '(transfer rails, Z axis and electromagnet, a prealign camera, a fine stage '
                                     'with its own camera) and aimed to run cassette pickup, angle correction and '
                                     'fine alignment from a single button, preparing the next wafer while the '
                                     'current one is aligned.'},
                              {'ko': '저는 따로 돌던 이송 패널과 정밀 얼라인 앱을 한 프로그램·한 보드로 묶어 연속 운전을 구현했고, 이송 14단계 자동 '
                                     '시퀀스와 Mega 펌웨어 통합, 프리얼라인 각도 측정을 맡았습니다. 아래 난제에서 다루는 정밀 얼라인의 키 검출·추적기는 '
                                     '팀원이 구현했으며, 저는 그 결과를 프리얼라인과 연속 운전에 연결했습니다.',
                               'en': 'I merged the separate transfer panel and fine-alignment app into one program '
                                     'on one board for continuous running, and built the 14-step transfer '
                                     'sequence, the Mega firmware integration and prealign angle measurement. '
                                     'The fine-alignment detector and tracker discussed below were implemented by '
                                     'teammates; I connected their output to prealign and the continuous run.'}]},
              {'id': 'detect-challenge',
               'label': {'ko': '난제 1 · 작은 키를 실장비 영상에서 찾기', 'en': 'Challenge 1 · Finding tiny keys on the rig'},
               'title': {'ko': '규칙 기반 OpenCV만으로, 실장비의 키를 계속 찾을 수 있을까?',
                         'en': 'Can rule-based OpenCV keep finding the keys on the real rig?'},
               'challenge': {'ko': '처음에는 밝기 임계값과 윤곽 모양으로 키를 찾는 OpenCV 경로로 정렬했습니다. 한 장면에서는 잘 동작했지만 키 종류마다 규칙을 '
                                   '따로 맞춰야 했고, 합성 영상으로 학습한 AI 모델은 실장비 프레임에서 두 키를 27.4%만 찾았습니다. 또 모델의 박스 좌표만으로는 '
                                   '1px 단위 정렬이 불가능했습니다.',
                             'en': 'We first aligned with an OpenCV path that finds keys by brightness thresholds '
                                   'and contour shape. It worked on one scene, but each key type needed its own '
                                   'rules, and a model trained on synthetic images found both keys in only 27.4% '
                                   'of rig frames. Box coordinates alone could not reach 1 px either.'},
               'decision': {'ko': '찾기와 재기를 나눴습니다. 실장비 프레임으로 파인튜닝한 YOLO가 키의 후보 위치를 찾고, SAM2는 키를 처음 잡을 때만 영역을 '
                                  '정제하며, 정렬 좌표는 원본 영상의 경계와 블롭 중심에서 서브픽셀로 측정합니다.',
                            'en': 'Finding and measuring were split: a YOLO model fine-tuned on rig frames finds '
                                  'candidate keys, SAM2 refines the region only when a key is first acquired, and '
                                  'alignment coordinates are measured at sub-pixel level from edges and blob '
                                  'centres in the original image.'},
               'paragraphs': [{'ko': '① OpenCV + 서브픽셀로 첫 정렬 — 2026-10-12 실장비에서 규칙 기반 검출과 경계 피팅으로 중심 차이를 124.98px에서 0.406px까지 '
                                     '줄였습니다. 동작은 확인했지만, 조명과 배경이 바뀔 때마다 규칙을 다시 맞춰야 하는 한계가 보였습니다.',
                               'en': '① First alignment with OpenCV + sub-pixel fitting — on 12 October 2026, '
                                     'rule-based detection and edge fitting reduced the centre gap from 124.98 px to '
                                     '0.406 px on the rig, but the rules needed retuning whenever lighting or '
                                     'background changed.'},
                              {'ko': '② YOLO + SAM2 관찰 시험 — 2026-10-02 실제 사진 9장으로 YOLO26n이 마스크 사각과 웨이퍼 키를 찾고, SAM 2.1이 그 '
                                     '박스 안을 분할하는 연결을 모터를 움직이지 않고 확인했습니다. 다만 합성 데이터로 학습한 모델은 실장비 프레임에서 '
                                     '두 키를 27.4%만 찾았습니다.',
                               'en': '② Observing YOLO + SAM2 — on 2 October 2026, nine real photos confirmed that '
                                     'YOLO26n could find mask squares and wafer keys and SAM 2.1 could segment inside '
                                     'those boxes, without moving any motor. The synthetic-trained model, however, '
                                     'found both keys in only 27.4% of rig frames.'},
                              {'ko': '③ 실장비 프레임으로 YOLO 파인튜닝 — 11월 5일 장비 운전 중 기록한 1,863프레임을 자동 라벨링해 YOLO11n을 학습했습니다. '
                                     '정지 프레임 383장에서 두 키 검출률이 27.4%에서 97.7%로 올랐고, 프레임당 52ms, OpenCV 측정과의 차이는 p95 0.36px였습니다. '
                                     '이 모델을 기본 검출기로 바꿨습니다.',
                               'en': '③ Fine-tuning YOLO on rig frames — 1,863 frames recorded on 5 November were '
                                     'auto-labelled to train YOLO11n. On 383 stationary frames, both-key detection '
                                     'rose from 27.4% to 97.7% at 52 ms per frame, within 0.36 px (p95) of the OpenCV '
                                     'measurement, and it became the default detector.'},
                              {'ko': '④ 박스는 후보, 좌표는 기하 측정 — 한 화면에 두 키 쌍을 담기 위해 입력을 1280으로 키웠고, 검은 스테이지 위에서 YOLO가 '
                                     '놓친 사각은 주변보다 어두운 국소 대비 피크로 채웠습니다. 두 키를 같은 크기의 2×2 사각 패턴으로 함께 맞춰, 한 점이 '
                                     '틀려도 중심이 흔들리지 않게 했습니다.',
                               'en': '④ Boxes as candidates, geometry for coordinates — the input grew to 1280 px to '
                                     'hold two key pairs in one view, and squares YOLO missed over the black stage '
                                     'were filled in as local contrast peaks. Both keys are fitted together as equal '
                                     '2×2 square patterns so one bad point does not move the centre.'}],
               'gallery': [('aligner/key-pipeline.jpg',
                            {'ko': '실장비 한 프레임의 카메라 원본 → YOLO 박스 → SAM2 분할 → 기하 측정 (저장소 README, 2026-11-20)',
                             'en': 'One rig frame: camera → YOLO boxes → SAM2 masks → geometric centres (repository README, 20 Nov 2026)'})],
               'evidence': [({'ko': 'YOLO 파인튜닝 전환 커밋', 'en': 'Switch to the fine-tuned YOLO'}, REPO + '/commit/ffbafc5')]},
              {'id': 'track-challenge',
               'label': {'ko': '난제 2 · 키가 겹쳐 가려질 때', 'en': 'Challenge 2 · When the keys hide each other'},
               'title': {'ko': '정렬이 거의 끝날수록 키가 안 보인다면, 무엇을 기준으로 맞출까?',
                         'en': 'If the keys disappear as alignment nears its end, what do we align to?'},
               'challenge': {'ko': '정렬이 끝나갈수록 웨이퍼 십자가 마스크 사각 위에 겹쳐 검출이 끊깁니다. 같은 사각이 일정한 간격으로 반복되기 때문에, '
                                   '프레임마다 새로 맞추면 한 칸(약 50px) 어긋난 위치에 잠기는 일이 2026-11-18 실장비에서 실제로 일어났습니다.',
                             'en': 'Near the end, the wafer crosses cover the mask squares and detection breaks. '
                                   'Because the squares repeat at a fixed pitch, refitting every frame locked onto '
                                   'a position one pitch (about 50 px) off, as happened on the rig on 18 November '
                                   '2026.'},
               'decision': {'ko': '보이는 것만 매번 새로 찾지 않고, 변하지 않는 것을 기준으로 추적했습니다. 고정된 마스크는 마지막으로 온전히 보인 위치를 '
                                  '유지하고, 웨이퍼 십자는 가려지지 않는 웨이퍼 원판 가장자리에서 위치를 잡은 뒤 템플릿 정합으로 몇 px 안에서 보정합니다.',
                            'en': 'Instead of re-finding only what is visible, tracking anchors on what does not '
                                  'change: the fixed mask keeps its last fully visible position, and each cross is '
                                  'placed from the uncovered wafer rim, then refined by template fitting within a '
                                  'few pixels.'},
               'paragraphs': [{'ko': '① 두 개만 보여도 마스크 키 복원 — 마지막으로 온전했던 키에서 이어 추적하거나, 가려진 사각이 어두운 쪽을 골라 사각 2개로도 '
                                     '키를 다시 세웠습니다.',
                               'en': '① Rebuilding a mask key from two squares — tracking from the last full key, or '
                                     'choosing the side whose hidden squares are dark.'},
                              {'ko': '② 고정 마스크 유지 — 마스크 판은 움직이지 않으므로, 한 번의 정렬 동안 8개가 모두 보였던 측정을 유지합니다. 십자가 '
                                     '근처에 없고 맞춤이 더 나을 때만 새 측정으로 교체해, 겹친 사각이 깨끗한 마스크를 덮어쓰지 않게 했습니다.',
                               'en': '② Holding the fixed mask — the mask plate never moves, so the last measurement '
                                     'with all eight squares is kept during a run and replaced only by a better fit '
                                     'with no cross nearby, so merged squares never overwrite a clean mask.'},
                              {'ko': '③ 웨이퍼 원판 가장자리로 십자 배치 — 반복되는 사각 격자 대신 원판 테두리와 십자까지의 상대 위치로 십자를 놓아 한 칸 '
                                     '어긋남을 없앴습니다. 테두리가 45%만 보여도 원판을 인정합니다. 기록 재생 201프레임에서 마스크 중심 변동은 최대 1.18px'
                                     '(p95 0.65px)였습니다.',
                               'en': '③ Placing crosses from the wafer rim — crosses are positioned from the disc edge '
                                     'and their offset rather than the repeating square grid, removing the one-pitch '
                                     'lock; the disc counts with 45% of its rim visible. Over 201 replayed frames the '
                                     'mask centre varied by at most 1.18 px (p95 0.65 px).'},
                              {'ko': '④ 프리얼라인으로 연결 (내 작업) — 프리얼라인 각도 측정은 공유 프레임을 640×480으로 줄여 쓰다 20px 남짓한 사각이 사라져 '
                                     '0/8로 계속 실패했습니다. 이 추적기가 원본 해상도에서 유지하는 고정 마스크 키를 좌표만 바꿔 재사용하고, 웨이퍼 십자는 '
                                     '180° 뒤집힘까지 판별해 매 장 보정각을 얻었습니다.',
                               'en': '④ Connecting it to prealign (my work) — prealign measurement used a shared frame '
                                     'downscaled to 640×480, where the ~20 px squares vanished and it kept failing '
                                     'with 0/8. I reused the fixed mask keys this tracker holds at full resolution, '
                                     'converting only coordinates, and added a 180° check for the wafer crosses, so '
                                     'every wafer got a correction angle.'}],
               'image': 'aligner/tracking-frame.jpg',
               'image_alt': {'ko': '십자가 마스크 사각 위에 겹친 상태에서 중심 오차 dx −0.2px, dy −1.1px로 추적 중인 정밀 카메라 화면 (실장비)',
                             'en': 'Fine camera while the crosses overlap the squares, tracking at dx −0.2 px, dy −1.1 px (rig)'},
               'evidence': [({'ko': '겹침 안전 추적 커밋', 'en': 'Overlap-safe tracking'}, REPO + '/commit/1425a2a')]},
              {'id': 'learning',
               'label': {'ko': '결과와 배운 점', 'en': 'Results & learning'},
               'title': {'ko': '모델을 고르는 것보다, 장비에서 멈추지 않게 잇는 일이 더 많았습니다.',
                         'en': 'Choosing models mattered less than keeping the rig from stopping.'},
               'paragraphs': [{'ko': '2026-12-04 연속 운전에서 웨이퍼별 최종 중심 오차는 #1 1.55px, #2 1.18px, #4 1.04px, #6 1.29px였고, 사람 개입 '
                                     '없이 다음 장으로 이어졌습니다. #6을 정렬하는 약 68초 동안 이송부는 #7을 꺼내 각도 측정까지 마쳤습니다. 수치는 영상 '
                                     'px 기준이며 μm 물리 교정은 다음 과제입니다. 팀은 2026 캡스톤디자인(종합설계) 경진대회에서 은상을 받았습니다.',
                               'en': 'In the 4 December 2026 run, final centre errors were 1.55 px (#1), 1.18 px '
                                     '(#2), 1.04 px (#4) and 1.29 px (#6), continuing without intervention; while '
                                     '#6 was aligned for about 68 s, the arm fetched and measured #7. Values are '
                                     'image pixels; μm calibration is future work. The team received the Silver '
                                     'Award at the 2026 Capstone Design Competition.'},
                              {'ko': '모델 하나의 정확도보다, 합성 데이터에서 실장비로 넘어갈 때 무엇이 깨지는지와 가려짐처럼 장비에서만 생기는 상황을 '
                                     '먼저 정의하는 것이 중요했습니다. AI는 후보를 찾고 좌표는 기하로 재는 역할 분리가 결과를 설명 가능하게 만들었습니다.',
                               'en': 'Defining what breaks between synthetic and rig images, and rig-only situations '
                                     'such as occlusion, mattered more than any single model’s accuracy. Letting AI '
                                     'find candidates while geometry measures coordinates kept results explainable.'},
                              {'ko': '포트가 바뀌고 USB 허브가 떨어지고, 축소된 프레임에서 키가 사라지는 문제는 코드만 봐서는 보이지 않았습니다. 실장비 로그와 '
                                     '화면을 함께 보며 어느 단계에서 멈췄는지 좁혀 가는 방식으로 연속 운전을 완성했습니다.',
                               'en': 'Changing ports, dropped USB hubs and keys lost in downscaled frames were not '
                                     'visible from the code alone. I completed the continuous run by narrowing down '
                                     'where it stopped using rig logs and the live screen together.'}],
               'image': 'aligner/overlap-ko.png', 'image_en': 'aligner/overlap-en.png',
               'image_alt': {'ko': '실장비 화면 녹화의 단계 전환 시각으로 그린 겹침 타임라인. #6 정밀 얼라인(144–212초)과 #7 가져오기·각도 측정이 겹칩니다.',
                             'en': 'Overlap timeline drawn from stage changes in the rig recording: fine alignment '
                                   'of #6 (144–212 s) overlaps fetching and measuring #7.'}}],
 'links': [({'ko': '프로젝트 저장소', 'en': 'Project repository'}, REPO),
           ({'ko': '통합 스테이션 설명', 'en': 'Integrated station notes'}, REPO + '/blob/main/docs/station.md'),
           ({'ko': '장비 인계 자료', 'en': 'Rig handover notes'}, REPO + '/blob/main/docs/handover-2026-11-20.md')],
 'review_note': {'ko': '2026.12.06 검토 · 저장소 커밋 기준으로 개인 기여(연속 운전·이송·프리얼라인)와 팀 구현(정밀 검출·추적)을 구분했습니다. 영상은 2026.12.04 실장비 운전의 화면 녹화와 동시 촬영본을 맞춰 편집했습니다.',
                 'en': 'Reviewed 6 December 2026 · Personal work (continuous run, transfer, prealign) and team work (fine detection and tracking) are separated by commit history. Videos pair the 4 December 2026 screen recording with simultaneous rig footage.'}}

# Stage clips: left = web HMI, right = the rig at the same moment (edited from the 2026-12-04 run).
STAGES = [
 {'id': 'fetch', 'number': '01', 'short': {'ko': 'FOUP 인출', 'en': 'Pick up'},
  'title': {'ko': '0 → 5단계 · ×5', 'en': 'Steps 0 → 5 · ×5'},
  'heading': {'ko': 'FOUP에서 웨이퍼를 한 장 꺼냅니다.', 'en': 'Pick one wafer from the cassette.'},
  'description': {'ko': 'X 레일로 FOUP 앞까지 가서 Y 레일과 리니어를 넣고, 전자석 ON 후 Z를 올려 웨이퍼를 듭니다.',
                  'en': 'The X rail moves to the cassette, the Y rail and linear axis reach in, the magnet turns on and Z lifts the wafer.'},
  'media': [{'file': 'aligner/fetch.mp4', 'poster': 'aligner/fetch.jpg', 'label': {'ko': '가져오기 · 5배속', 'en': 'Pickup · 5× speed'}}]},
 {'id': 'prealign', 'number': '02', 'short': {'ko': '두 키 각도 측정', 'en': 'Measure angle'},
  'title': {'ko': '7 → 8단계 · ×2', 'en': 'Steps 7 → 8 · ×2'},
  'heading': {'ko': '정지 상태에서 마스크와 웨이퍼 키의 각도를 잽니다.', 'en': 'Measure mask and wafer key angles at rest.'},
  'description': {'ko': '정밀 카메라의 마스크 키와 웨이퍼 카메라의 십자를 검출해, 두 키 쌍의 기준선 각도 차이로 보정각을 계산합니다.',
                  'en': 'Mask keys from the fine camera and crosses from the wafer camera give the correction angle from the two baselines.'},
  'media': [{'file': 'aligner/prealign.mp4', 'poster': 'aligner/prealign.jpg', 'label': {'ko': '각도 측정 · 2배속', 'en': 'Angle measurement · 2× speed'}},
            {'image': 'aligner/prealign-panel.jpg', 'label': {'ko': '측정 결과 · 보정각 -40.53°', 'en': 'Result · correction −40.53°'}}]},
 {'id': 'transfer', 'number': '03', 'short': {'ko': '이송 + θ 회전', 'en': 'Rotate in transit'},
  'title': {'ko': '9단계 · ×4', 'en': 'Step 9 · ×4'},
  'heading': {'ko': '옮기는 동안 각도를 미리 돌립니다.', 'en': 'Rotate while moving.'},
  'description': {'ko': 'X 레일 250,000스텝 이동 중 회전축(D8)을 보정각에 비례해 한 번 구동합니다. ±1.5° 이내면 회전을 생략합니다.',
                  'en': 'During the 250,000-step X move, the rotation axis (D8) turns once in proportion to the angle; within ±1.5° it is skipped.'},
  'media': [{'file': 'aligner/transfer.mp4', 'poster': 'aligner/transfer.jpg', 'label': {'ko': '이송·회전 · 4배속', 'en': 'Transfer & rotation · 4× speed'}}]},
 {'id': 'handover', 'number': '04', 'short': {'ko': '정밀 스테이지 투입', 'en': 'Hand over'},
  'title': {'ko': '9.5 → 14단계 · ×4', 'en': 'Steps 9.5 → 14 · ×4'},
  'heading': {'ko': '정밀 스테이지에 내려놓고 자동으로 정렬을 시작합니다.', 'en': 'Place on the fine stage and start aligning automatically.'},
  'description': {'ko': '정밀 X 32,000스텝 이동, Z 하강, 전자석 OFF. 이송 팔이 빠지면 정밀 얼라인이 확인 없이 시작됩니다.',
                  'en': 'Fine X moves 32,000 steps, Z lowers and the magnet releases; once the arm retracts, fine alignment starts.'},
  'media': [{'file': 'aligner/handover.mp4', 'poster': 'aligner/handover.jpg', 'label': {'ko': '넘기기 · 4배속', 'en': 'Handover · 4× speed'}}]},
 {'id': 'fine-align', 'number': '05', 'short': {'ko': '검출·추적 정렬', 'en': 'Detect & track'},
  'title': {'ko': '정밀 얼라인 · ×3', 'en': 'Fine alignment · ×3'},
  'heading': {'ko': 'YOLO로 키를 찾고, 가려져도 추적하며 θ → X·Y를 맞춥니다.', 'en': 'Find keys with YOLO, track through overlap, correct θ then X·Y.'},
  'description': {'ko': '왼쪽은 운전 화면의 정밀 카메라를 확대한 것입니다. 이 시간 동안 이송부는 다음 웨이퍼 #7을 가져와 각도를 잽니다.',
                  'en': 'The left side zooms into the HMI’s fine camera. Meanwhile, the transfer arm fetches wafer #7 and measures its angle.'},
  'media': [{'file': 'aligner/fine-align.mp4', 'poster': 'aligner/fine-align.jpg', 'label': {'ko': '정밀 얼라인 · 3배속', 'en': 'Fine alignment · 3× speed'}}]},
 {'id': 'finish', 'number': '06', 'short': {'ko': '완료 → 다음 장', 'en': 'Next wafer'},
  'title': {'ko': 'ALIGN FINISH · ×3', 'en': 'ALIGN FINISH · ×3'},
  'heading': {'ko': '끝나면 바로 다음 웨이퍼를 넘깁니다.', 'en': 'When done, the next wafer goes straight in.'},
  'description': {'ko': '#6 완료(1.29px) 후 마스크 판을 올리고 정밀 X·Y를 원위치로 돌린 뒤, 미리 각도를 재 둔 #7을 바로 이송합니다.',
                  'en': 'After #6 finishes (1.29 px), the mask plate rises, fine X·Y return, and the pre-measured #7 is sent in.'},
  'media': [{'file': 'aligner/finish.mp4', 'poster': 'aligner/finish.jpg', 'label': {'ko': '완료와 다음 장 · 3배속', 'en': 'Finish & next wafer · 3× speed'}}]},
]
