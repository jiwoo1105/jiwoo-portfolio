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
               'label': {'ko': '프로젝트와 나의 역할', 'en': 'Project & contribution'},
               'title': {'ko': '영상 파일을, 다시 활용할 수 있는 모션 데이터로.',
                         'en': 'From video files to reusable motion data.'},
               'paragraphs': [{'ko': '공연 영상에는 여러 사람의 움직임이 담겨 있지만, 그대로는 모션 학습용 데이터로 사용하기 어렵습니다. 공연 구간을 찾고 사람별 '
                                     '자세를 연결한 뒤, 누락과 떨림을 처리하고 사용할 클립을 골라 설명까지 붙이는 과정이 필요합니다.',
                               'en': 'Performance footage contains rich human motion, but it is not '
                                     'immediately usable as motion-learning data. It needs interval '
                                     'detection, identity-aware pose tracking, gap handling, smoothing, clip '
                                     'selection and descriptions.'},
                              {'ko': 'ETRI 연구과제에서 모션 처리와 데이터셋 구축 파이프라인을 구현하고, 중간 출력부터 최종 영상과 JSON까지 대응 관계를 '
                                     '검수했습니다. 시연은 DMZ의 G010 구간을 중심으로 각 단계의 실제 결과를 보여줍니다.',
                               'en': 'In this ETRI research project, I implemented motion processing and '
                                     'dataset construction and checked correspondence from intermediate '
                                     'outputs to final video and JSON. The demo presents actual stage '
                                     'outputs, focusing on DMZ segment G010.'}]},
              {'id': 'quality',
               'label': {'ko': '처리와 검증', 'en': 'Processing & validation'},
               'title': {'ko': '결과가 생성됐는지뿐 아니라, 서로 맞는지도 확인합니다.',
                         'en': 'Check correspondence, not just whether files exist.'},
               'paragraphs': [{'ko': '누락 모션 보완은 같은 인물의 관측 사이에서 적용 조건을 확인합니다. ID가 바뀐 인물을 무조건 합치거나, 긴 가림을 모두 '
                                     '복원하는 방식으로 다루지 않습니다.',
                               'en': 'Motion completion checks conditions between observations of the same '
                                     'identity. It does not indiscriminately merge changed IDs or '
                                     'reconstruct every long occlusion.'},
                              {'ko': '클립을 선택한 뒤 영상 길이와 프레임 수, 모션 배열, 인원수, JSON의 파일 참조를 대조합니다. FSR은 발 미끄러짐을, '
                                     'Jerk는 움직임의 급격한 변화를 점검하는 데 사용했습니다. 지면 추정 표본이 부족한 FSR은 평가 불가 사유를 남깁니다.',
                               'en': 'After selection, video duration and frame counts are checked against '
                                     'motion arrays, performer counts and JSON file references. FSR examines '
                                     'foot sliding, while Jerk examines abrupt changes in motion. FSR '
                                     'records an unavailable reason when ground-estimation samples are '
                                     'insufficient.'}],
               'note': {'ko': '위 6단계는 기능을 이해하기 위한 구성입니다. 실제 처리에서는 누락 보완, 클립 선택, 스무딩 등을 실행 경로에 맞춰 연결합니다.',
                        'en': 'The six stages explain the functions. The execution path connects gap '
                              'completion, clip selection and smoothing in their implementation order.'}},
              {'id': 'full-demo',
               'label': {'ko': '전체 시연 영상', 'en': 'Full demonstration'},
               'title': {'ko': '명령어부터 단계별 결과 파일까지.', 'en': 'From the command line to stage outputs.'},
               'paragraphs': [{'ko': '터미널 명령어와 폴더에서 파일을 여는 장면, G010의 선택 클립과 JSON 확인 과정을 담은 전체 데모입니다. 필요한 단계는 '
                                     '위의 짧은 영상으로 먼저 살펴볼 수 있습니다.',
                               'en': 'The complete demo shows the terminal command, opening stage-output '
                                     'files, selected G010 clips and JSON inspection. Use the shorter videos '
                                     'above to explore individual stages first.'}],
               'video': 'etri/full-demo.mp4',
               'poster': 'etri/overview.jpg',
               'caption': {'ko': '전체 데모 · 약 5분 49초 · 무음',
                           'en': 'Full demo · approximately 5 min 49 sec · silent'}}],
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
