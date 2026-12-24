# -*- coding: utf-8 -*-
"""Korean (ko) and German (de) translations for the /features/ page."""

DATA = {
    "ko": {
        "title": "Flipic Lens 주요 기능 | Mac 사진 뷰어, 콜라주, EXIF, 셀렉 및 인쇄",
        "desc": "Flipic Lens의 모든 기능을 실제 화면과 함께 정리했습니다. 방향키 폴더 탐색, 무료 초점·노출 점검, 벡터 도형과 템플릿을 갖춘 콜라주 스튜디오, EXIF와 저작권 증명, 셀렉, 오프라인 OCR, 일괄 인쇄까지 확인해 보세요.",
        "crumb": "주요 기능",
        "eyebrow": "Flipic Lens 주요 기능",
        "h1": "열자마자 바로 쓰는,<br>모든 기능 안내",
        "lede": "Flipic Lens는 macOS 기본 미리보기에서 폴더의 다음 사진으로 넘어가지 않는 불편을 해결하려고 만들었습니다. 이후 초점 확인, 콜라주와 포스터 레이아웃, EXIF와 저작권 증명, 사진 셀렉, 오프라인 텍스트 인식, 인쇄 기능까지 차곡차곡 더했습니다. 실제 화면과 함께 각 기능의 쓰임새와 무료·Pro 구분을 정리했습니다.",
        "cta_title": "사진 보기, 초점 점검, 기본 격자, OCR, EXIF 프레임과 인쇄는 모두 무료입니다",
        "home_cta_lead": "<strong>어떤 기능이 더 있는지 궁금하신가요?</strong> 실제 화면과 단축키를 곁들여 기능별로 자세히 정리했습니다.",
        "home_cta_btn": "전체 기능 보기",
        "modules": [
            {
                "id": "viewing",
                "badge": "무료",
                "title": "사진 탐색, 필름스트립 및 지원 포맷",
                "what": "Finder에서 사진 한 장만 더블클릭하면 카탈로그 가져오기 없이 방향키로 폴더 전체를 넘길 수 있습니다. 포맷도 가리지 않습니다.",
                "points": [
                    (
                        "한 장만 열어 폴더 전체를 빠르게 탐색",
                        "<kbd>←</kbd> <kbd>→</kbd> 키로 폴더 안의 사진을 연속으로 넘기면 다음 컷은 백그라운드에서 미리 준비됩니다. 외장하드나 exFAT 메모리 카드의 미리보기는 Mac 내장 SSD에 캐시해 다시 열 때도 로컬 디스크에 가까운 속도로 뜹니다.",
                    ),
                    (
                        "하단·좌측·우측으로 옮기는 필름스트립",
                        "설정 › 썸네일에서 썸네일 필름스트립 위치를 하단, 왼쪽, 오른쪽 중 편한 곳에 둘 수 있습니다. 좌우 세로 배치에서는 <kbd>↑</kbd> <kbd>↓</kbd> 키로도 이전·다음 사진이 넘어가며 화면 중앙을 가리지 않습니다.",
                    ),
                    (
                        "부드러운 확대와 46종 이상 포맷 지원",
                        "스크롤이나 핀치로 포인터 위치를 확대하고, <kbd>⌥ Option</kbd> 키를 누른 채 드래그하면 사진 중심 기준으로 부드럽게 확대·축소됩니다. JPG, PNG, HEIC, WebP, AVIF, JXL, PSD, ICO, ICNS, EXR, TGA, 움직이는 GIF, Live Photo와 26종 카메라 RAW를 바로 열며, Finder용 색상별 아이콘 18종을 함께 제공합니다.",
                    ),
                ],
                "captions": [
                    "사진 한 장만 열어도 폴더 전체를 넘길 수 있으며, 하단·좌우 필름스트립과 우측 상단 ⇅ 정렬을 지원합니다",
                    "46종 이상 이미지 포맷과 26종 카메라 RAW를 지원하며, 포맷 배지와 18종 Finder 색상 아이콘으로 한눈에 구분됩니다",
                ],
                "link_labels": [
                    "Mac에서 더블클릭 후 다음 사진 넘기기",
                    "지원하는 46종+ 포맷과 Finder 아이콘",
                    "외장하드에서 사진 탐색 속도 높이기",
                ],
            },
            {
                "id": "inspection",
                "badge": "무료",
                "title": "초점 확인, 노출 점검 및 나란히 비교",
                "what": "Lightroom을 켜지 않고도 뷰어 안에서 바로 핀이 맞았는지, 하이라이트가 날아갔는지, 카메라가 어디에 초점을 잡았는지 확인할 수 있습니다.",
                "points": [
                    (
                        "0 키를 눌러 포인터 위치 100% 확대",
                        "인물의 눈이나 디테일 위에 마우스 포인터를 올리고 <kbd>0</kbd> 키를 누르고 있으면 그 지점을 중심으로 즉시 100% 확대됩니다. 손을 떼면 원래 크기로 돌아와 휠을 오갈 필요가 없습니다.",
                    ),
                    (
                        "히스토그램, 제브라, 초점 피킹과 카메라 AF 포인트",
                        "<kbd>H</kbd>로 실시간 RGB 히스토그램과 클리핑 비율을, <kbd>J</kbd>로 빨간 하이라이트·파란 암부 제브라를, <kbd>K</kbd>로 초점 피킹을, <kbd>A</kbd>로 카메라의 원본 AF 포인트(EXIF SubjectArea, XMP MWG-RS, Sony·Fujifilm MakerNotes)를 띄웁니다. 네 가지 모두 무료입니다.",
                    ),
                    (
                        "2장·4장 동기화 비교",
                        "연사 중 어느 컷을 남길지 고민될 때 <kbd>C</kbd>로 2장, <kbd>⇧C</kbd>로 4장을 나란히 띄우세요. 확대와 이동이 함께 움직여 같은 부위의 선명도를 정확히 비교할 수 있습니다.",
                    ),
                ],
                "captions": [
                    "확인할 부위 위에 포인터를 두고 0 키를 누르면 즉시 100%로 확대되며, 손을 떼면 화면 맞춤으로 돌아옵니다",
                    "무료 단일 점검 도구: 실시간 히스토그램(H), 클리핑 제브라(J), 초점 피킹(K), 카메라 원본 AF 포인트(A)",
                ],
                "link_labels": [
                    "초점·히스토그램·클리핑 점검하기",
                    "Mac에서 26종 카메라 RAW 바로 보기",
                ],
            },
            {
                "id": "collage",
                "badge": "격자·긴 스트립 무료 · 자유 캔버스 Pro",
                "title": "콜라주와 포스터 레이아웃",
                "what": "간단한 격자나 긴 스트립 이어 붙이기부터 배경, 벡터 도형, 도형 마스크, 포스터 타이포그래피, 재사용 템플릿까지 콜라주 스튜디오 한 곳에서 마무리할 수 있습니다.",
                "points": [
                    (
                        "기본 격자, 긴 스트립과 자유 캔버스",
                        "기본 격자와 가로·세로 긴 스트립은 무료입니다. Pro의 자유 캔버스에서는 종이 질감, 단색, 그라데이션, 사용자 배경을 고르고 선택한 사진 몇 장만 다른 배치에 영향 없이 2×2나 3×3으로 정렬할 수 있습니다. 사진 보관함을 왼쪽 세로로 붙이고 너비를 넓히면(108–360 pt) 썸네일도 함께 커집니다.",
                    ),
                    (
                        "사진을 끌어 넣으면 프레임이 되는 벡터 도형",
                        "사각형, 타원, 아치, 캡슐, 마름모, 육각형, 별, 직선, 속이 빈 외곽선 프레임을 지원합니다. 불투명도, 채우기, 테두리, 점선으로 꾸미거나 닫힌 도형 안에 사진을 끌어 넣어 깔끔하게 마스킹할 수 있으며, 프레임 안 자르기와 확대, 테두리도 그대로 조절할 수 있습니다.",
                    ),
                    (
                        "포스터 타이포그래피와 텍스트 프리셋",
                        "구간별 서식, 굵게·기울임·밑줄·대문자 전환, 자간, 행간, 세로쓰기와 호 모양 곡선 텍스트, 글자 그림자, 외곽선, 반투명 둥근 배경을 지원합니다. 현재 사진의 촬영 정보를 자동으로 불러오는 EXIF 바를 포함해 4가지 시작 프리셋이 들어 있어 올려 두고 바로 글자만 바꾸면 됩니다.",
                    ),
                    (
                        "재사용 가능한 .flipiclayout 템플릿 저장",
                        "완성한 레이아웃은 ‘내 템플릿’에 저장하거나 <code>.flipiclayout</code> 파일 하나로 내보낼 수 있습니다. 배경과 장식 도형, 텍스트는 그대로 남고 아치나 원형 사진 자리는 번호가 매겨진 점선 프레임으로 바뀌어, 다음 번에 새 사진을 골라 ‘순서대로 채우기’만 누르면 됩니다.",
                    ),
                ],
                "captions": [
                    "자유 캔버스 왼쪽의 도형 도구와 포스터 텍스트 프리셋, 오른쪽에서 불투명도·채우기·테두리·점선을 조절합니다",
                    "아치나 원형 도형에 사진을 끌어 넣으면 바로 마스킹되며, 오른쪽에서 프레임 모양과 확대 비율을 바꿀 수 있습니다",
                    "굵게·기울임·밑줄·대문자, 행간, 글자 그림자, 외곽선, 둥근 배경을 지원하는 텍스트 편집기",
                    "사진 보관함을 왼쪽 세로로 옮기고 오른쪽 경계를 끌어 넓히면 썸네일을 더 크게 볼 수 있습니다",
                    ".flipiclayout 템플릿으로 저장하면 장식 요소와 텍스트는 유지되고 도형 사진 자리는 번호가 붙은 프레임으로 바뀝니다",
                    "캔버스에서 본 레이아웃, 벡터 도형, 타이포그래피 그대로 출력된 포스터 결과물",
                ],
                "link_labels": [
                    "Mac 콜라주 스튜디오 사용법",
                    "여러 장을 긴 스트립으로 이어 붙이기",
                ],
            },
            {
                "id": "exif",
                "badge": "기본 정보 무료 · 프로 EXIF 및 증명서 Pro",
                "title": "사진 정보, 프로 EXIF 및 저작권 증명",
                "what": "평소 촬영 설정과 위치는 I 키로 가볍게 확인하고, 바디 일련번호나 셔터 횟수 조회, 오프라인 저작권 증명서가 필요할 때는 Pro에서 ⌘I를 누르면 됩니다.",
                "points": [
                    (
                        "촬영 설정부터 보여 주는 사진 정보 (I, 무료)",
                        "카메라, 렌즈, 셔터 속도, 조리개, ISO, 초점거리, 촬영 날짜, 색상 프로파일, IPTC 캡션(macOS 15 이상 온디바이스 번역 지원)을 우선 표시하고, 위치 지도는 클릭할 때만 불러옵니다. 구형 macOS에서 최신 Fujifilm 바디의 RAF를 읽을 때도 내장 JPEG 폴백으로 열어 줍니다.",
                    ),
                    (
                        "태그 검색과 사이드바 고정 (⌘I, Pro)",
                        "60개 이상의 EXIF와 제조사 MakerNotes 항목을 검색해 Nikon, Sony, Canon, Fujifilm의 바디·렌즈 일련번호와 셔터 횟수를 바로 확인합니다. 핀 아이콘으로 자주 보는 항목만 골라 사이드바의 ‘기본’과 ‘전체’ 보기를 구성할 수 있습니다.",
                    ),
                    (
                        "오프라인 원본 저작권 증명서 생성 (Pro)",
                        "원본 사진을 외부 서버에 올리지 않고 Mac 안에서 바디·렌즈 일련번호, 셔터 횟수, 같은 카메라로 찍은 미공개 인접 연사, 원본 파일 SHA-256 해시를 한 문서로 정리해 PDF나 PNG로 내보냅니다.",
                    ),
                ],
                "captions": [
                    "무료 I 키 사진 정보 패널: 촬영 설정을 맨 위에 두고 IPTC 캡션과 클릭 시 열리는 지도를 함께 표시합니다",
                    "프로 EXIF(⌘I): 바디·렌즈 일련번호와 셔터 횟수를 검색하고 핀으로 사이드바 항목을 고정합니다",
                    "하드웨어 정보, 인접 원본 컷, SHA-256 해시를 Mac에서 오프라인으로 묶어 내보낸 저작권 증명서 PDF",
                ],
                "link_labels": [
                    "Mac에서 사진 EXIF 정보 보기",
                    "셔터 횟수 확인 및 원본 저작권 증명",
                    "사진 IPTC 캡션 읽기와 번역",
                ],
            },
            {
                "id": "culling",
                "badge": "별점·정리 모드 무료 · 워크벤치 Pro",
                "title": "별점, 정리 모드와 워크벤치",
                "what": "행사나 웨딩 촬영본 수백 장을 Lightroom에 넣기 전에 먼저 추려 두세요. 별점, 컬러 라벨, RAW+JPG 페어가 그대로 이어집니다.",
                "points": [
                    (
                        "Lightroom과 호환되는 별점·컬러 라벨 (무료)",
                        "<kbd>1</kbd>–<kbd>5</kbd> 키로 별점을, <kbd>6</kbd>–<kbd>9</kbd> 키로 컬러 라벨을 붙입니다. 표준 XMP로 기록되어(JPEG·HEIC는 무손실 삽입, RAW는 같은 이름의 .xmp 저장) Lightroom, Bridge, Capture One에서 바로 읽힙니다. 삭제와 무손실 90° 회전 시 RAW+JPG 페어가 함께 움직입니다.",
                    ),
                    (
                        "오프라인 정리 모드 (⇧⌘K, 무료)",
                        "Mac 내부에서 폴더를 분석해 유사 연사, 완전 중복 파일, 눈 감은 사진, 흔들린 컷을 묶어 주고 그룹마다 가장 선명한 사진을 표시합니다. 직접 확인하기 전에는 휴지통으로 옮기지 않으며, 실수로 지워도 <kbd>⌘Z</kbd>로 되돌릴 수 있습니다.",
                    ),
                    (
                        "Pro 5가지 뷰 워크벤치와 눈 확대 (⌥⌘B)",
                        "그리드, 그리드+확대 보기, 필름스트립, 단일 보기, 2~9장 다중 비교를 오가며 작업합니다. <kbd>E</kbd> 키로 인물 눈 위치로 바로 확대해 초점을 확인하거나, 고객이 보낸 파일명 목록을 붙여 넣어 해당 원본만 한꺼번에 선택할 수 있습니다.",
                    ),
                ],
                "captions": [
                    "표준 XMP 별점과 컬러 라벨을 지원하며, 모든 단축키는 설정에서 바꿀 수 있습니다",
                    "무료 오프라인 정리 모드(⇧⌘K): 연사, 중복, 눈 감음, 흔들린 사진을 자동으로 분류합니다",
                    "Pro 워크벤치(⌥⌘B): 5가지 뷰, 프로젝트 탭, 별점 필터와 우측 사진 정보 패널을 함께 씁니다",
                    "Pro 2~9장 다중 비교: 여러 후보 컷을 확대·이동 동기화로 한 화면에서 대조합니다",
                    "Pro 눈 확대(E): 인물 사진에서 눈 위치로 바로 이동해 초점 정확도를 확인합니다",
                ],
                "link_labels": [
                    "행사·웨딩 사진 빠르게 셀렉하기",
                    "고객 파일명 목록으로 원본 일괄 매칭",
                    "Flipic Lens Pro 기능 살펴보기",
                ],
            },
            {
                "id": "batch",
                "badge": "OCR·복구·이름 변경 무료 · 로컬 검색 Pro",
                "title": "텍스트 복사, 로컬 검색과 일괄 도구",
                "what": "스크린샷에서 글자나 표를 복사하고, 확장자가 잘못된 .jpg를 고치고, EXIF 기준으로 이름을 바꾸거나 HEIC 폴더를 JPG로 변환하는 일을 따로 유틸리티 없이 처리합니다.",
                "points": [
                    (
                        "이미지 속 텍스트와 표를 바로 복사 (무료, 오프라인)",
                        "사진을 열면 Mac에서 곧바로 글자를 인식해 드래그 복사나 우클릭 전체 복사가 가능합니다. 설정에서 약 13 MB 선택형 로컬 OCR 모델을 내려받으면 스크린샷과 표 인식 정확도가 높아지며, 표는 Excel이나 Numbers에 행·열 그대로 붙여넣어집니다.",
                    ),
                    (
                        "잘못된 이미지 확장자 감지 및 복구 (무료)",
                        "PNG나 WebP 파일에 .jpg 확장자가 붙어 있으면 Finder 썸네일이 깨지거나 Photoshop에서 오류가 납니다. Flipic Lens는 열자마자 실제 포맷을 알려 주고, 폴더 전체를 무손실로 올바른 확장자로 되돌리거나 표준 JPEG로 변환합니다.",
                    ),
                    (
                        "EXIF 일괄 이름 변경, 포맷 변환과 로컬 검색",
                        "<code>{date}_{camera}_{focal}_{seq}</code> 템플릿으로 폴더 전체 이름을 바꾸며(.xmp, Live .MOV, 카메라·드론 보조 파일도 함께 변경), 긴 변 픽셀 제한·목표 MB 용량·GPS/일련번호 제거 옵션과 함께 일괄 변환할 수 있습니다. Pro에서는 업로드 없이 자연어로 로컬 폴더 사진을 찾을 수 있습니다.",
                    ),
                ],
                "captions": [
                    "사진 위에서 오프라인으로 텍스트를 바로 선택해 복사하며, 로컬 모델 설치 시 표 구조도 유지됩니다",
                    "Pro 로컬 검색: 사진을 외부로 보내지 않고 일상 표현으로 로컬 폴더에서 원하는 장면을 찾습니다",
                    "일괄 포맷 변환과 크기 조절: 긴 변 제한, 용량 상한(MB), 메타데이터 개인정보 옵션을 함께 지원합니다",
                ],
                "link_labels": [
                    "이미지 속 텍스트·표 오프라인 복사",
                    "PNG/WebP가 .jpg로 저장된 파일 복구",
                    "EXIF 정보로 사진 이름 일괄 변경",
                    "HEIC 폴더를 JPG로 일괄 변환",
                ],
            },
            {
                "id": "output",
                "badge": "프레임·워터마크·인쇄 무료 · 필름·LUT Pro",
                "title": "EXIF 프레임, 필름 룩, 워터마크와 인쇄",
                "what": "SNS 공유용 여백 프레임, 필름 색감, 고객 시안 워터마크, 여러 장을 한 페이지에 담는 PDF 밀착인화까지 원본을 건드리지 않고 마무리합니다.",
                "points": [
                    (
                        "EXIF 포토 프레임 (⇧B, 무료)",
                        "카메라, 렌즈, 초점거리, 조리개, 셔터 속도, ISO, 날짜를 하단 여백에 자동으로 조판합니다. 원본 비율과 4:5, 1:1, 16:9 비율에 흰색·검정·블러 배경을 고를 수 있으며, 단일 저장과 일괄 내보내기 모두 무료로 적용됩니다.",
                    ),
                    (
                        "10가지 필름 룩과 커스텀 .cube 3D LUT (⇧F)",
                        "‘Warm Portrait’와 ‘Classic B&amp;W’ 2종은 무료이며, 나머지 8종과 커스텀 .cube 3D LUT 가져오기는 Pro 기능입니다. 강도, 그레인, 할레이션을 조절해 다음 사진으로 넘겨도 유지되고, <kbd>\\</kbd> 키를 누르고 있으면 원본과 바로 비교할 수 있습니다.",
                    ),
                    (
                        "워터마크와 다중 사진 인쇄·PDF (⌘P, 무료)",
                        "텍스트나 로고 워터마크를 대각선 반복 또는 9개 위치에 배치할 수 있으며, <code>{index}</code>로 고객 시안 번호를 자동 부여합니다. 여러 장을 선택해 <kbd>⌘P</kbd>를 누르면 페이지당 1~16장 배치, 여백, 파일명 표시를 설정해 바로 인쇄하거나 PDF 밀착인화로 저장합니다.",
                    ),
                ],
                "captions": [
                    "무료 EXIF 포토 프레임(⇧B): 카메라 모델, 렌즈, 노출 정보를 하단 여백에 자동 배치합니다",
                    "필름 룩과 .cube 3D LUT 패널(⇧F): 강도, 그레인, 할레이션을 실시간으로 조절합니다",
                    "무료 워터마크 편집기: 텍스트·로고, 대각선 반복이나 9개 위치 배치와 {index} 자동 번호를 지원합니다",
                    "무료 다중 사진 인쇄 및 PDF 저장(⌘P): 한 페이지에 1~16장 배치와 여백·파일명 옵션을 제공합니다",
                ],
                "link_labels": [
                    "사진에 EXIF 촬영 정보 프레임 넣기",
                    "Mac에서 .cube 3D LUT 미리보기와 적용",
                    "한 페이지에 여러 장 인쇄 및 PDF 만들기",
                ],
            },
        ],
    },
    "de": {
        "title": "Flipic Lens Funktionen | Mac-Bildbetrachter, Collage, EXIF, Culling & Druck",
        "desc": "Was Flipic Lens auf dem Mac kann, mit echten Screenshots: Blättern per Pfeiltaste, kostenlose Fokus- und Clipping-Overlays, Collage-Studio mit Vektorformen und Vorlagen, EXIF und Urhebernachweis, Culling, Offline-OCR und Stapeldruck.",
        "crumb": "Funktionen",
        "eyebrow": "Flipic Lens Funktionen",
        "h1": "Was es kann,<br>und wie es funktioniert",
        "lede": "Flipic Lens entstand, weil macOS Vorschau nach einem Doppelklick nicht zum nächsten Foto im Ordner springt. Mit der Zeit kamen Schärfeprüfung, Collage- und Posterlayout, EXIF und Urhebernachweis, Culling, Offline-Texterkennung und Druckfunktionen dazu. Hier findest du alle Bereiche mit echten Screenshots und klarer Trennung zwischen kostenlos und Pro.",
        "cta_title": "Ansehen, Fokus-Overlays, Raster, OCR, EXIF-Rahmen und Drucken sind kostenlos",
        "home_cta_lead": "<strong>Möchtest du dir alle Werkzeuge genauer ansehen?</strong> Hier findest du den kompletten Überblick mit Screenshots und Tastenkürzeln.",
        "home_cta_btn": "Alle Funktionen ansehen",
        "modules": [
            {
                "id": "viewing",
                "badge": "Kostenlos",
                "title": "Blättern, Filmstreifen & Formate",
                "what": "Klicke im Finder ein Foto doppelt an und blättere mit den Pfeiltasten durch den ganzen Ordner – ohne Katalogimport und ohne Formatüberraschungen.",
                "points": [
                    (
                        "Eine Datei öffnen, den ganzen Ordner durchsehen",
                        "Mit <kbd>←</kbd> <kbd>→</kbd> gehst du das gesamte Verzeichnis durch, während die nächsten Bilder im Hintergrund dekodiert werden. Vorschauen von exFAT-Karten und externen Festplatten landen im SSD-Cache deines Macs, sodass sich das erneute Öffnen fast wie lokal anfühlt.",
                    ),
                    (
                        "Filmstreifen unten, links oder rechts andocken",
                        "Lege unter „Einstellungen › Miniaturen“ fest, wo die Miniaturleiste sitzen soll. Steht sie hochkant links oder rechts, blätterst du auch mit <kbd>↑</kbd> und <kbd>↓</kbd>, und das Hauptmotiv bleibt frei.",
                    ),
                    (
                        "Feinfühliger Zoom & 46+ Formate",
                        "Scrolle oder ziehe per Trackpad zum Zoomen am Mauszeiger, oder halte <kbd>⌥ Option</kbd> beim Ziehen für einen gleichmäßigen Zoom um die Bildmitte. Öffnet JPG, PNG, HEIC, WebP, AVIF, JXL, PSD, ICO, ICNS, EXR, TGA, animierte GIFs, Live Photos und 26 Kamera-RAW-Formate – samt 18 farbigen Finder-Symbolen.",
                    ),
                ],
                "captions": [
                    "Ein Foto öffnen und den ganzen Ordner durchblättern – mit unterem oder seitlichem Filmstreifen und ⇅-Schnellsortierung",
                    "46+ Bildformate und 26 Kamera-RAWs, auf Wunsch mit Format-Badges und 18 farbcodierten Finder-Symbolen",
                ],
                "link_labels": [
                    "Am Mac per Pfeiltaste zum nächsten Foto",
                    "46+ Formate & Finder-Dateisymbole",
                    "Fotos auf externen Laufwerken schneller öffnen",
                ],
            },
            {
                "id": "inspection",
                "badge": "Kostenlos",
                "title": "Schärfeprüfung, Belichtung & Direktvergleich",
                "what": "Prüfe Schärfe, ausgefressene Lichter, abgesoffene Tiefen und das Kamera-AF-Feld direkt im Betrachter – ohne erst Lightroom zu starten.",
                "points": [
                    (
                        "0 gedrückt halten für die 100-%-Lupe am Zeiger",
                        "Führe den Mauszeiger über ein Auge oder feine Details und halte <kbd>0</kbd> gedrückt: Die Ansicht springt direkt auf 100 % an dieser Stelle und kehrt beim Loslassen zur Gesamtansicht zurück.",
                    ),
                    (
                        "Histogramm, Zebras, Fokus-Peaking & AF-Feld",
                        "Drücke <kbd>H</kbd> für Live-RGB-Histogramme, <kbd>J</kbd> für rote/blaue Clipping-Zebras, <kbd>K</kbd> für Fokus-Peaking und <kbd>A</kbd> für das ursprüngliche AF-Messfeld der Kamera (EXIF SubjectArea, XMP MWG-RS sowie Sony- und Fujifilm-MakerNotes). Alle vier sind kostenlos.",
                    ),
                    (
                        "Synchroner 2er- und 4er-Vergleich",
                        "Drücke <kbd>C</kbd> für zwei Fotos nebeneinander oder <kbd>⇧C</kbd> für vier. Zoomen und Verschieben laufen synchron mit, damit du bei Serien direkt dieselbe Stelle auf Schärfe vergleichen kannst.",
                    ),
                ],
                "captions": [
                    "0 über einem Detail gedrückt halten, sofort auf 100 % prüfen und beim Loslassen zurück zur Vollansicht",
                    "Kostenlose Prüf-Overlays: Live-Histogramm (H), Clipping-Zebras (J), Fokus-Peaking (K) und AF-Feld (A)",
                ],
                "link_labels": [
                    "Fokus, Histogramm & Zebras prüfen",
                    "26 Kamera-RAW-Formate am Mac ansehen",
                ],
            },
            {
                "id": "collage",
                "badge": "Raster & Streifen kostenlos · Freie Leinwand Pro",
                "title": "Collage & Poster-Layout",
                "what": "Vom schnellen Raster und langen Fotostreifen bis zum Magazin-Poster mit Vektorformen, Fotomasken, Typografie und wiederverwendbaren Vorlagen – alles direkt im Collage-Studio.",
                "points": [
                    (
                        "Raster, Fotostreifen & freie Leinwand",
                        "Standardraster sowie horizontale und vertikale Fotostreifen sind kostenlos. Auf der freien Leinwand in Pro wählst du Papiertexturen, Volltonfarben, Verläufe oder eigene Hintergrundbilder und ordnest eine Auswahl lokal als 2×2- oder 3×3-Raster an, ohne den Rest zu verschieben. Die Fotobox lässt sich links andocken und breiter ziehen (108–360 pt) für größere Miniaturen.",
                    ),
                    (
                        "Vektorformen, die zugleich Fotomasken sind",
                        "Füge Rechtecke, Ellipsen, Bögen, Kapseln, Rauten, Sechsecke, Sterne, Linien und hohle Rahmen hinzu. Passe Deckkraft, Füllung, Kontur und Strichelung als Dekoration an – oder ziehe ein Foto in eine geschlossene Form, um es sauber zuzuschneiden, während Ausschnitt, Rahmenzoom und Kontur bearbeitbar bleiben.",
                    ),
                    (
                        "Poster-Typografie & fertige Text-Bausteine",
                        "Gestalte Text mit abschnittsweisen Stilen, Fett/Kursiv/Unterstrichen/Großbuchstaben, Laufweite, Zeilenhöhe, vertikalem Satz oder Bogenpfaden, Textschatten, Konturen und abgerundeten Hintergründen. Vier Start-Bausteine sind dabei – darunter eine EXIF-Zeile, die Kameradaten direkt aus deinem Foto liest.",
                    ),
                    (
                        "Als .flipiclayout-Vorlage speichern & wiederverwenden",
                        "Sichere jedes Layout unter „Meine Vorlagen“ oder exportiere eine einzelne <code>.flipiclayout</code>-Datei. Hintergründe, Zierformen und Texte bleiben erhalten, während Bogen- oder Kreisfotos zu nummerierten Platzhaltern für „Der Reihe nach füllen“ werden.",
                    ),
                ],
                "captions": [
                    "Formwerkzeuge und Poster-Textbausteine links; Deckkraft, Füllung, Kontur und Strichelung direkt rechts",
                    "Foto in eine Bogen- oder Kreisform ziehen zum Maskieren – oder Rahmenform und Rahmenzoom nachträglich ändern",
                    "Texteditor mit B/I/U/Großbuchstaben, Zeilenhöhe, Textschatten, Kontur und abgerundetem Hintergrund",
                    "Die Fotobox lässt sich links hochkant andocken und am rechten Rand breiter ziehen",
                    "Als .flipiclayout-Vorlage gesichert: Zierrahmen und Text bleiben, maskierte Fotos werden nummerierte Platzhalter",
                    "Exportiertes Poster – eins zu eins wie Layout, Vektorformen und Typografie auf der Leinwand",
                ],
                "link_labels": [
                    "Collage-Studio im Überblick",
                    "Mehrere Fotos als langen Streifen verbinden",
                ],
            },
            {
                "id": "exif",
                "badge": "Basisdaten kostenlos · Pro-EXIF & Nachweis Pro",
                "title": "Foto-Info, Pro-EXIF & Urhebernachweis",
                "what": "Mit I siehst du sofort die wichtigsten Kameradaten und Bildbeschreibungen; in Pro öffnet ⌘I Seriennummern, Auslösungen und den Offline-Urhebernachweis.",
                "points": [
                    (
                        "Kameradaten zuerst in der Foto-Info (I, kostenlos)",
                        "Zeigt Kamera, Objektiv, Verschlusszeit, Blende, ISO, Brennweite, Datum, Farbprofil und IPTC-Bildbeschreibungen (mit lokaler Übersetzung ab macOS 15) sowie eine Karte auf Klick. Enthält ein RAF-JPEG-Fallback für neuere Fujifilm-Kameras unter älterem macOS.",
                    ),
                    (
                        "Durchsuchbares Pro-EXIF & angeheftete Felder (⌘I, Pro)",
                        "Durchsuche über 60 EXIF- und MakerNotes-Felder samt Gehäuse- und Objektiv-Seriennummern sowie Auslösungen bei Nikon, Sony, Canon und Fujifilm. Per Pin bestimmst du selbst, welche Felder in „Wichtigste“ und „Alle“ stehen.",
                    ),
                    (
                        "Offline-Urheber- und Metadatennachweis (Pro)",
                        "Erstelle direkt auf deinem Mac ein sauberes PDF oder PNG mit Geräte-Seriennummern, Auslösungen, unveröffentlichten Nachbaraufnahmen derselben Kamera und SHA-256-Prüfsummen – keine Datei verlässt deinen Rechner.",
                    ),
                ],
                "captions": [
                    "Kostenlose Foto-Info per I-Taste: Kameradaten oben, darunter IPTC-Beschreibung und Karte auf Klick",
                    "Pro-EXIF (⌘I): Gehäuse-/Objektiv-Seriennummern und Auslösungen suchen und Felder an die Seitenleiste heften",
                    "Offline erzeugter Urhebernachweis als PDF mit Hardware-Merkmalen, Nachbaraufnahmen und SHA-256-Hashes",
                ],
                "link_labels": [
                    "EXIF- und Fotodaten am Mac ansehen",
                    "Auslösungen prüfen & Urheberschaft nachweisen",
                    "IPTC-Bildbeschreibungen lesen & übersetzen",
                ],
            },
            {
                "id": "culling",
                "badge": "Sterne & Aufräummodus kostenlos · Arbeitsbereich Pro",
                "title": "Bewertungen, Aufräummodus & Arbeitsbereich",
                "what": "Sortiere nach einem Shooting erst die Treffer aus, bevor du in Lightroom importierst – Sterne, Farbmarkierungen und RAW+JPG-Paare bleiben sauber synchron.",
                "points": [
                    (
                        "Lightroom-kompatible Sterne & Farbmarkierungen (kostenlos)",
                        "Bewerte mit <kbd>1</kbd>–<kbd>5</kbd> und setze Farbmarkierungen mit <kbd>6</kbd>–<kbd>9</kbd>. Gespeichert wird im Standard-XMP-Format (verlustfrei in JPEG/HEIC, als .xmp-Sidecar für RAW), sodass Lightroom, Bridge und Capture One alles direkt übernehmen. Löschen und verlustfreies 90°-Drehen halten RAW+JPG-Paare zusammen.",
                    ),
                    (
                        "Lokaler Aufräummodus (⇧⌘K, kostenlos)",
                        "Prüft den Ordner direkt auf deinem Mac, gruppiert Serien, exakte Duplikate, geschlossene Augen und unscharfe Bilder und markiert das schärfste Foto pro Gruppe. Nichts landet im Papierkorb, bevor du bestätigst – und <kbd>⌘Z</kbd> macht es sofort rückgängig.",
                    ),
                    (
                        "Pro-Arbeitsbereich mit 5 Ansichten & Zoom auf die Augen (⌥⌘B)",
                        "Wechsle zwischen Raster, Raster + Lupe, Filmstreifen, Einzelbild und 2–9er-Mehrfachvergleich. Mit <kbd>E</kbd> springst du direkt auf die Augen im Porträt, oder du fügst eine Dateinamenliste von Kundinnen und Kunden ein, um die passenden Originale automatisch auszuwählen.",
                    ),
                ],
                "captions": [
                    "Standard-XMP-Sterne und Farbmarkierungen – jedes Tastenkürzel lässt sich in den Einstellungen anpassen",
                    "Kostenloser Offline-Aufräummodus (⇧⌘K): gruppiert Serien, Duplikate, geschlossene Augen und Unschärfe",
                    "Pro-Arbeitsbereich (⌥⌘B) mit fünf Ansichten, Projekt-Tabs, Sternefilter und angedockter Foto-Info",
                    "Pro-Mehrfachvergleich für 2–9 Bilder mit synchronem Zoom und Verschieben",
                    "Pro-Zoom auf die Augen (E) springt bei Porträts direkt ins Gesicht zur Schärfeprüfung",
                ],
                "link_labels": [
                    "Event- und Hochzeitsfotos schneller aussortieren",
                    "Dateinamenliste von Kunden abgleichen",
                    "Alles in Flipic Lens Pro ansehen",
                ],
            },
            {
                "id": "batch",
                "badge": "OCR, Korrektur & Umbenennen kostenlos · Suche Pro",
                "title": "Text kopieren, lokale Suche & Stapelwerkzeuge",
                "what": "Ziehe Text oder Tabellen aus Screenshots, repariere falsch benannte .jpg-Dateien, benenne nach EXIF um oder wandle ganze HEIC-Ordner ohne Zusatztools um.",
                "points": [
                    (
                        "Text & Tabellen direkt aus jedem Bild kopieren (kostenlos, offline)",
                        "Die Erkennung startet sofort beim Öffnen – per Maus markieren und kopieren oder per Rechtsklick die ganze Seite übernehmen. Mit dem optionalen ~13 MB großen lokalen OCR-Modell bleiben bei Tabellen sogar Zeilen und Spalten für Excel oder Numbers erhalten.",
                    ),
                    (
                        "Falsche Bildendungen erkennen & korrigieren (kostenlos)",
                        "PNG- oder WebP-Dateien mit .jpg-Endung machen Finder-Vorschauen kaputt und lösen Fehler in Photoshop aus. Flipic Lens zeigt sofort das echte Format und korrigiert ganze Ordner verlustfrei.",
                    ),
                    (
                        "EXIF-Umbenennung, Stapelkonvertierung & lokale Suche",
                        "Benenne Ordner nach <code>{date}_{camera}_{focal}_{seq}</code> um (samt .xmp, Live-.MOV und Kamera-/Drohnen-Begleitdateien), konvertiere und verkleinere im Stapel mit MB-Obergrenze sowie optionaler GPS-/Seriennummer-Entfernung – oder durchsuche lokale Ordner in Pro mit ganz normalen Suchbegriffen.",
                    ),
                ],
                "captions": [
                    "Offline-Textauswahl direkt auf dem Bild, auf Wunsch mit lokalem Modell für präzise Tabellen-OCR",
                    "Lokale Pro-Suche findet Fotos anhand alltagssprachlicher Beschreibungen – ganz ohne Cloud-Upload",
                    "Stapelkonvertierung & Größenänderung mit Kantenlimit, MB-Obergrenze und Datenschutz-Schaltern",
                ],
                "link_labels": [
                    "Text & Tabellen offline aus Bildern kopieren",
                    "Falsch benannte PNG/WebP-.jpg-Dateien reparieren",
                    "Fotos per EXIF-Daten stapelweise umbenennen",
                    "HEIC stapelweise in JPG umwandeln",
                ],
            },
            {
                "id": "output",
                "badge": "Rahmen, Wasserzeichen & Druck kostenlos · LUTs Pro",
                "title": "EXIF-Rahmen, Filmlooks, Wasserzeichen & Druck",
                "what": "Mach Fotos fürs Teilen, für Kunden-Proofs oder für gedruckte Kontaktabzüge fertig – deine Originaldateien bleiben dabei immer unangetastet.",
                "points": [
                    (
                        "EXIF-Fotorahmen (⇧B, kostenlos)",
                        "Setzt Kamera, Objektiv, Brennweite, Blende, Verschlusszeit, ISO und Datum automatisch auf weiße, schwarze oder weichgezeichnete Ränder im Originalformat sowie 4:5, 1:1 oder 16:9 – für Einzelbilder und Stapelexporte.",
                    ),
                    (
                        "10 Filmlooks & eigene .cube-3D-LUTs (⇧F)",
                        "Zwei Filmlooks sind kostenlos; Pro schaltet die übrigen acht sowie den Import eigener .cube-3D-LUTs frei. Passe Stärke, Korn und Halation an, behalte den Look beim Weiterblättern bei und halte <kbd>\\</kbd> für das Original.",
                    ),
                    (
                        "Wasserzeichen & Mehrfachdruck / PDF (⌘P, kostenlos)",
                        "Setze Text- oder Logo-Wasserzeichen gekachelt oder an 9 Positionen – mit automatischer <code>{index}</code>-Nummerierung für Kundenauswahlen. Mit <kbd>⌘P</kbd> ordnest du mehrere ausgewählte Fotos zu 1–16 pro Seite an und druckst sie oder sicherst einen mehrseitigen PDF-Kontaktabzug.",
                    ),
                ],
                "captions": [
                    "Kostenlose EXIF-Fotorahmen (⇧B) mit automatischen Kamera-, Objektiv- und Belichtungsangaben",
                    "Filmlooks & .cube-3D-LUT-Panel (⇧F) mit Reglern für Stärke, Korn und Halation",
                    "Kostenloser Wasserzeichen-Editor für Text oder Logo, gekachelt oder 9-fach positionierbar mit {index}",
                    "Kostenloser Mehrfachdruck & PDF-Kontaktabzug (⌘P) für 1–16 Fotos pro Seite",
                ],
                "link_labels": [
                    "EXIF-Fotorahmen am Mac hinzufügen",
                    ".cube-3D-LUTs ansehen & anwenden",
                    "Mehrere Fotos auf einer Seite drucken & als PDF sichern",
                ],
            },
        ],
    },
}
