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
 'video': 'aligner/fine-align.mp4',
 'poster': 'aligner/fine-align.jpg',
 'caption': {'ko': '왼쪽 웹 운전 화면 · 오른쪽 같은 시각 실제 장비', 'en': 'Web HMI (left) · the rig at the same moment (right)'},
 'facts': [({'ko': '수상', 'en': 'Award'},
            {'ko': '2026 캡스톤디자인 경진대회 은상 · 팀 성과', 'en': '2026 Capstone Design Competition, Silver · Team award'},
            True),
           ({'ko': '결과', 'en': 'Result'},
            {'ko': '웨이퍼 4장 연속 정렬 · 최종 중심 오차 1.04–1.55 px',
             'en': 'Four wafers aligned in a row · final centre error 1.04–1.55 px'},
            False)],
 'sections': [{'id': 'problem',
               'label': {'ko': '프로젝트와 나의 역할', 'en': 'Project & contribution'},
               'title': {'ko': '따로 돌던 이송과 정렬을, 멈추지 않는 하나의 공정으로.',
                         'en': 'Turning separate transfer and alignment tools into one continuous process.'},
               'paragraphs': [{'ko': '마스크 얼라이너는 고정된 마스크의 기준 키에 웨이퍼의 키를 맞추는 장비입니다. 팀은 이송부(레일·Z·전자석), 프리얼라인 '
                                     '카메라, 정밀 스테이지와 정밀 얼라인 카메라로 장비를 만들었고, 소프트웨어는 처음에 이송 패널과 정밀 얼라인 앱이 따로 '
                                     '돌았습니다.',
                               'en': 'A mask aligner matches a wafer’s keys to the reference keys of a fixed '
                                     'mask. The team built a transfer arm (rails, Z axis, electromagnet), a '
                                     'prealign camera and a fine stage with its own camera. At first, the transfer '
                                     'panel and the fine-alignment app ran separately.'},
                              {'ko': '저는 두 프로그램을 하나로 묶어 버튼 한 번으로 FOUP 인출부터 정밀 정렬까지 이어지게 하고, 한 장을 정렬하는 동안 다음 '
                                     '웨이퍼를 가져와 각도까지 재 두는 연속 운전을 구현했습니다. 이송 14단계 자동 시퀀스와 Mega 펌웨어, 프리얼라인 각도 '
                                     '측정도 담당했습니다. 정밀 얼라인의 키 검출·측정·추적기는 팀원이 구현했습니다.',
                               'en': 'I combined the two programs so one button runs from cassette pickup to fine '
                                     'alignment, and implemented a continuous mode that fetches and measures the '
                                     'next wafer while the current one is aligned. I also built the 14-step '
                                     'transfer sequence, the Mega firmware integration and prealign angle '
                                     'measurement. Teammates implemented the fine-alignment key detector, '
                                     'measurement and tracker.'}]},
              {'id': 'overlap',
               'label': {'ko': '난제 1 · 한 보드에서 두 공정 동시에', 'en': 'Challenge 1 · Two processes, one board'},
               'title': {'ko': '정밀 얼라인이 도는 동안, 이송부도 멈추지 않게 하려면?',
                         'en': 'How can transfer keep moving while fine alignment runs?'},
               'challenge': {'ko': '두 앱이 각자 시리얼 포트를 열어 한 번에 하나만 보드를 쓸 수 있었고, 펌웨어도 레일을 하나씩만 구동했습니다. 정지 명령은 모든 '
                                   '축을 멈췄고, 두 쪽이 동시에 응답을 기다리면 서로의 완료 응답을 가져갈 수 있었습니다.',
                             'en': 'Each app opened its own serial port, so only one could use the board, and the '
                                   'firmware drove one rail at a time. Stop halted every axis, and two waiting '
                                   'callers could consume each other’s completion replies.'},
               'decision': {'ko': '보드 연결을 하나로 두고 정밀 앱은 같은 모양의 링크로 명령을 보내게 했습니다. 응답은 축 글자별 우편함으로 나눠 기다리는 쪽에만 '
                                  '전달하고, 정지는 각 공정의 축만 멈추도록 나눴습니다.',
                            'en': 'One process owns the board; the fine-alignment app sends commands through a '
                                  'link with the same interface. Replies are routed by axis letter to whoever '
                                  'waits on them, and stop is split so each process halts only its own axes.'},
               'paragraphs': [{'ko': '펌웨어 v2로 레일 4개를 동시에 구동하고, 정밀 카메라 프레임은 프리얼라인 측정이 빌려 쓰도록 공유했습니다. 그 위에서 '
                                     '가져오기 → (정밀 종료 대기) → 넘기기 → 정밀 START → 다음 가져오기를 반복하는 파이프라인을 만들었습니다.',
                               'en': 'With firmware v2 driving four rails at once and the fine camera’s frames '
                                     'shared with prealign measurement, I built a loop of fetch → (wait for fine '
                                     'alignment) → hand over → start fine alignment → fetch the next wafer.'}],
               'outcome': {'ko': '2026-12-04 실장비 운전에서 웨이퍼 #6을 정렬하는 약 68초 동안 이송부가 #7을 FOUP에서 꺼내 8단계 각도 측정까지 마쳤고, '
                                 '#6이 끝나자 확인 없이 바로 넘겼습니다.',
                           'en': 'In the 4 December 2026 rig run, while wafer #6 was aligned for about 68 s, the '
                                 'transfer arm fetched #7 and finished its angle measurement, then handed it over '
                                 'as soon as #6 was done.'},
               'image': 'aligner/overlap-ko.png', 'image_en': 'aligner/overlap-en.png',
               'image_alt': {'ko': '실장비 화면 녹화의 단계 전환 시각으로 그린 겹침 타임라인. #6 정밀 얼라인(144–212초)과 #7 가져오기·각도 측정이 겹칩니다.',
                             'en': 'Overlap timeline drawn from stage changes in the rig recording: fine alignment '
                                   'of #6 (144–212 s) overlaps fetching and measuring #7.'},
               'evidence': [({'ko': '통합 스테이션 설명', 'en': 'Integrated station notes'}, REPO + '/blob/main/docs/station.md'),
                            ({'ko': '연속 운전 PR', 'en': 'Continuous-run PR'}, REPO + '/pull/10')]},
              {'id': 'prealign',
               'label': {'ko': '난제 2 · 프리얼라인 각도', 'en': 'Challenge 2 · Prealign angle'},
               'title': {'ko': '정밀 스테이지에 닿기 전에, 각도를 얼마나 돌려야 하는지 알려면?',
                         'en': 'How much should the wafer turn before it reaches the fine stage?'},
               'challenge': {'ko': '프리얼라인은 마스크 키(정밀 카메라)와 웨이퍼 십자(웨이퍼 카메라)의 각도 차이로 보정각을 구합니다. 그런데 공유 프레임을 '
                                   '640×480으로 줄여 쓰면서 20px 남짓한 마스크 사각이 사라져 “마스크 사각점 0/8”로 측정이 계속 실패했습니다.',
                             'en': 'The correction angle comes from the mask keys (fine camera) and the wafer '
                                   'crosses (wafer camera). Because the shared frame was downscaled to 640×480, '
                                   'the ~20 px mask squares vanished and measurement kept failing with 0/8 '
                                   'squares.'},
               'decision': {'ko': '마스크는 움직이지 않는 판이라는 점을 이용했습니다. 정밀 얼라인 검출기가 원본 해상도에서 이미 잡은 마스크 키를 좌표만 '
                                  '변환해 재사용하고, 웨이퍼 십자는 180° 뒤집힘까지 판별했습니다.',
                            'en': 'The mask plate never moves, so I reused the mask keys the fine-alignment '
                                  'detector had already found at full resolution, converting only the '
                                  'coordinates, and added a 180° check for the wafer crosses.'},
               'paragraphs': [{'ko': '키 하나가 아니라 두 키 쌍을 잇는 기준선의 각도를 비교해 한 점의 오차 영향을 줄였습니다. 회전은 정밀 스테이지로 이송하는 '
                                     '동안 함께 수행해 대기 시간을 늘리지 않습니다.',
                               'en': 'Comparing the baseline between two key pairs, rather than a single key, '
                                     'reduces the effect of one bad point. The rotation runs during transfer to '
                                     'the fine stage, adding no waiting time.'}],
               'outcome': {'ko': '실장비에서 매 장 보정각을 얻었습니다. 영상 속 #6은 마스크 88.63°, 웨이퍼 129.16°로 보정각 -40.53°, #7은 85.12°였습니다.',
                           'en': 'The rig produced a correction angle for every wafer: −40.53° for #6 (mask '
                                 '88.63°, wafer 129.16°) and 85.12° for #7.'},
               'image': 'aligner/prealign-panel.jpg',
               'image_alt': {'ko': '운전 화면의 프리얼라인 패널 · 두 카메라의 키 검출과 보정각', 'en': 'Prealign panel in the HMI: keys from both cameras and the correction angle'},
               'evidence': [({'ko': '정밀 카메라 마스크 키 재사용 커밋', 'en': 'Reuse fine-camera mask keys'}, REPO + '/commits/main/tools/key_prealign.py')]},
              {'id': 'fine',
               'label': {'ko': '정밀 얼라인 · 검출과 추적 (팀 구현)', 'en': 'Fine alignment · Detection & tracking (team)'},
               'title': {'ko': '키가 서로 겹쳐 가려져도, 중심을 놓치지 않습니다.',
                         'en': 'Keeping the centres even when the keys hide each other.'},
               'paragraphs': [{'ko': 'YOLO(입력 1280)가 마스크 사각 8개와 웨이퍼 십자 2개를 찾고, 좌표는 박스가 아니라 원본 영상의 블롭 중심과 경계에서 잽니다. '
                                     '키를 처음 잡는 경로에서는 SAM 2.1로 사각 영역을 분할해 정제하는 옵션도 갖췄습니다. θ를 먼저 맞춘 뒤 X·Y를 새 영상으로 '
                                     '다시 재며 반복 보정하고, 중심 차이 1.0px 이내가 3회 연속이면 완료합니다.',
                               'en': 'YOLO at 1280 px finds eight mask squares and two wafer crosses; coordinates '
                                     'come from blob centres and edges in the original image, not the boxes. An '
                                     'acquisition path can refine the squares with SAM 2.1 segmentation. θ is '
                                     'corrected first, then X·Y with fresh frames, finishing after three '
                                     'consecutive readings within 1.0 px.'},
                              {'ko': '정렬이 끝나갈수록 웨이퍼 십자가 마스크 사각 위에 겹쳐 검출이 끊깁니다. 추적기는 고정된 마스크를 마지막으로 8개가 모두 '
                                     '보였던 위치로 유지하고, 십자는 가려지지 않는 웨이퍼 원판 가장자리와 십자까지의 상대 위치로 이어 잡은 뒤 템플릿 정합으로 '
                                     '몇 px 안에서 보정합니다. 반복되는 사각 격자에 한 칸 어긋나 잠기던 문제를 이렇게 막았습니다.',
                               'en': 'Near alignment, the crosses overlap the squares and detection breaks. The '
                                     'tracker holds the fixed mask at its last fully visible position and places '
                                     'each cross from the uncovered wafer rim plus its offset, refining by '
                                     'template fitting within a few pixels. This stopped the fit from locking one '
                                     'square pitch off.'}],
               'image': 'aligner/tracking-frame.jpg',
               'image_alt': {'ko': '십자가 마스크 사각 위에 겹친 상태에서 중심 오차 dx −0.2px, dy −1.1px로 추적 중인 정밀 카메라 화면 (실장비)',
                             'en': 'Fine camera while the crosses overlap the squares, tracking at dx −0.2 px, dy −1.1 px (rig)'},
               'gallery': [('aligner/key-pipeline.jpg',
                            {'ko': '실장비 한 프레임의 카메라 원본 → YOLO 박스 → SAM2 분할 → 기하 측정 (저장소 README, 2026-11-20)',
                             'en': 'One rig frame: camera → YOLO boxes → SAM2 masks → geometric centres (repository README, 20 Nov 2026)'})]},
              {'id': 'learning',
               'label': {'ko': '결과와 배운 점', 'en': 'Results & learning'},
               'title': {'ko': '알고리즘보다, 공정이 멈추지 않게 잇는 일이 더 많았습니다.',
                         'en': 'Most of the work was keeping the process from stopping.'},
               'paragraphs': [{'ko': '2026-12-04 연속 운전에서 웨이퍼별 최종 중심 오차는 #1 1.55px, #2 1.18px, #4 1.04px, #6 1.29px였고, 사람 개입 '
                                     '없이 다음 장으로 이어졌습니다. 수치는 영상 px 기준이며 μm 물리 교정은 다음 과제입니다. 팀은 2026 캡스톤디자인(종합설계) '
                                     '경진대회에서 은상을 받았습니다.',
                               'en': 'In the 4 December 2026 run, final centre errors were 1.55 px (#1), 1.18 px '
                                     '(#2), 1.04 px (#4) and 1.29 px (#6), continuing to the next wafer without '
                                     'intervention. Values are image pixels; physical μm calibration is future '
                                     'work. The team received the Silver Award at the 2026 Capstone Design '
                                     'Competition.'},
                              {'ko': '포트가 바뀌고 USB 허브가 떨어지고, 축소된 프레임에서 키가 사라지는 문제는 코드만 봐서는 보이지 않았습니다. 실장비 로그와 '
                                     '화면을 함께 보며 어느 단계에서 멈췄는지 좁혀 가는 방식으로 연속 운전을 완성했습니다.',
                               'en': 'Changing ports, dropped USB hubs and keys lost in downscaled frames were not '
                                     'visible from the code alone. I completed the continuous run by narrowing '
                                     'down where it stopped using rig logs and the live screen together.'}]}],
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
