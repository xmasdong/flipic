# -*- coding: utf-8 -*-
"""Korean (ko) extended guides, hub, and changelog for flipic.app."""


def get_extra(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> dict:
    t_patch = {
        "lang_aria": "언어 선택",
        "guides_hub_path": "/ko/guides/",
        "changelog_path": "/ko/changelog/",
        "all_guides_link": "전체 34개 가이드 보기 →",
    }

    guides_hub = {
        "title": "Mac 사진 뷰어 & RAW 셀렉 가이드 모음",
        "desc": (
            "맥 미리보기(Preview) 방향키 넘기기, RAW 고속 열람, 외장하드·exFAT 대용량 사진 셀렉, "
            "꿀뷰·Photo Mechanic·FastRawViewer 비교, 히스토그램·초점 점검 및 HEIC 일괄 변환 가이드 모음."
        ),
        "h1": "Mac 사진 뷰어 및 RAW 셀렉 가이드",
        "lede": (
            "맥 미리보기에서 방향키로 다음 사진을 넘기는 방법부터 외장하드·exFAT 대용량 RAW 폴더 셀렉, "
            "꿀뷰·Photo Mechanic·FastRawViewer 등 주요 Mac 사진 뷰어 비교, 100% 초점·히스토그램 점검까지 "
            "실제 촬영 워크플로에 바로 쓸 수 있는 34개의 가이드를 모았습니다."
        ),
        "categories": [
            (
                "Mac 사진 보기 · 외장하드 속도 · 윈도우 전환",
                [
                    "mac-preview-next-image",
                    "view-exif-data-photo-info-mac",
                    "view-raw-files-mac",
                    "mac-image-viewer-psd-ico-icns-webp-avif-finder-icons",
                    "fast-photo-viewer-external-hard-drive-mac",
                    "cull-large-photo-folders-exfat-mac",
                    "mac-photo-viewer-benchmark",
                    "irfanview-for-mac",
                    "mac-photo-viewer-like-windows",
                ],
            ),
            (
                "Mac 사진 뷰어 및 셀렉 프로그램 비교",
                [
                    "compare",
                    "photo-mechanic-alternative-mac",
                    "fastrawviewer-alternative-mac",
                    "adobe-bridge-alternative-mac",
                    "xnview-mp-alternative-mac",
                    "apolloone-alternative",
                    "flowvision-alternative",
                    "open-source-image-viewers-mac",
                ],
            ),
            (
                "사진 셀렉 워크플로 · 초점 점검 · 변환",
                [
                    "cull-photos-on-mac",
                    "cull-before-lightroom",
                    "multi-camera-raw-jpg-culling-export-mac",
                    "check-focus-histogram-zebra-mac",
                    "compare-photos-side-by-side-mac",
                    "mac-photo-collage-maker-grid-freeform",
                    "combine-photos-side-by-side-vertical-mac",
                    "batch-resize-compress-images-mac",
                    "copy-text-from-image-mac-offline",
                    "check-shutter-count-serial-copyright-proof-mac",
                    "print-multiple-photos-one-page-contact-sheet-mac",
                    "batch-convert-heic-to-jpg-mac",
                    "exif-photo-frame-mac",
                    "exif-batch-rename-photos-mac",
                    "cube-lut-preview-photos-mac",
                    "match-client-photo-list-mac",
                    "read-iptc-caption-mac",
                    "fix-wrong-image-extension-mac",
                ],
            ),
        ],
    }

    changelog = {
        "title": "업데이트 내역 (릴리스 노트)",
        "desc": (
            "Flipic Lens 버전별 업데이트 내역: 상단 RAW/RAW+JPG 배지, 워크벤치 6~9 컬러 라벨, "
            "멀티 카메라 포맷별 선택 내보내기, exFAT 외장하드 5만 장 1초 미만 로딩, 시간순 ⌘Z 실행 취소, 날짜 범위 필터."
        ),
        "intro": (
            '<p>현재 최신 버전은 <strong>{VERSION}</strong>(약 '
            + SIZE
            + ')입니다. 전체 버전 기록과 설치 파일은 <a href="https://github.com/xmasdong/flipic/releases">GitHub Releases</a>에서 확인할 수 있습니다.</p>'
        ),
        "entries": [
            (
                "1.0.87",
                "2026-12-14",
                [
                    "뷰어 창의 파일 이름 캡슐이 이제 기본적으로 상단 중앙에 고정되며 선명한 RAW / RAW+JPG 배지를 표시합니다('JPG와 RAW 합쳐 보기'를 켠 경우 + CR3, + ARW 같은 페어 확장자도 함께 표시되며 배지를 클릭해 바로 전환할 수 있습니다. 표시 방식은 설정 › 보기 › 파일 이름 및 형식에서 변경 가능). 하단 필름스트립 썸네일에도 깔끔한 RAW / R+J 모서리 배지가 추가되었습니다.",
                    "상단 단축 버튼(워크벤치, 필름 룩, 정렬, 사진 정보, 고정, 공유)을 하단 플로팅 도구 막대와 분리했습니다. 이제 하단 도구 막대를 숨겨도 상단 버튼은 사라지지 않으며, 새 창을 열 때 상단 버튼이 2.5초간 잠시 표시됩니다. 설정 › 보기에는 '상단 단축 버튼 항상 표시' 옵션이 추가되었습니다.",
                    "워크벤치 상단 바에 대칭형 '뷰어 ↗' 버튼(및 워크벤치 활성화 시 '뷰어 창으로 전환' 메뉴 제목)을 추가하고, 워크벤치 그리드·필름스트립·큰 미리보기 전체에 RAW / R+J 배지를 적용했습니다. 단일 사진 보기 헤더를 정리해 '그리드로 돌아가기' 버튼과 필터 바 자동 접기를 넣었으며, 설정 › 마우스 및 트랙패드에 단일 사진을 더블클릭해 그리드 보기로 돌아가는 선택 옵션도 추가했습니다.",
                ],
            ),
            (
                "1.0.86",
                "2026-12-13",
                [
                    "워크벤치에서 컬러 라벨 단축키가 동작하지 않던 문제를 수정했습니다. 사진을 선택한 뒤 6(빨강), 7(노랑), 8(초록), 9(파랑) 키로 색상을 지정하고, 같은 키를 한 번 더 눌러 해제할 수 있습니다.",
                    "워크벤치에서 여러 장의 사진에 컬러 라벨을 한꺼번에 적용하거나 우클릭 메뉴에서 색상을 고를 수 있습니다. 썸네일과 큰 미리보기 모두에 색상 점이 표시되며, ⌘Z로 실행 취소하고 ⇧⌘Z로 다시 실행합니다.",
                    "워크벤치와 뷰어 모두에서 숫자 키패드의 6–9 키로 컬러 태그를 지정할 수 있습니다. 사용자가 직접 지정한 단축키가 있는 경우 사용자 설정이 우선 적용됩니다.",
                ],
            ),
            (
                "1.0.85",
                "2026-12-13",
                [
                    "뷰어와 워크벤치의 '폴더로 내보내기…'에서 파일 형식을 골라 내보낼 수 있습니다. 멀티 카메라 촬영 후 'RAW만'을 선택해 Canon CR3, Sony ARW 또는 둘 다를 개별 선택할 수 있으며, 현재 선택된 사진에 실제로 들어 있는 형식과 각 장수만 목록에 표시됩니다.",
                    "RAW를 내보낼 때 별점과 라벨이 기록된 같은 이름의 .xmp 파일이 기본으로 함께 포함되며, 원하면 체크를 해제할 수 있습니다. 'JPG만'에서는 HEIC, PNG 같은 다른 정지 이미지 형식도 개별 선택할 수 있습니다.",
                    "워크벤치에 새로 추가된 파일 형식 필터는 별점·채택 표시 필터와 함께 조합해 쓸 수 있습니다. 예를 들어 별 5개를 준 CR3 사진만 골라 볼 수 있습니다.",
                ],
            ),
            (
                "1.0.84",
                "2026-12-13",
                [
                    "수정: exFAT, NTFS 등으로 포맷된 외장하드의 대용량 폴더를 워크벤치에서 열 때 '불러오는 중' 상태에 오래 머물던 문제를 해결했습니다. 이제 50,000장 폴더가 2분 이상 걸리던 것에서 1초 미만 만에 표시됩니다.",
                    "개선: 워크벤치가 한 번 읽은 별점을 기억하므로 같은 폴더를 다시 열 때 몇 분씩 기다리지 않고 1성·2성 등 별점별 장수가 즉시 표시됩니다. Lightroom이나 Bridge에서 별점을 바꾼 사진은 자동으로 다시 읽어 구버전 별점이 남지 않습니다.",
                    "수정: 워크벤치 창이 활성화된 상태에서 도움말 › 진단 정보 내보내기…를 눌렀을 때 반응이 없던 문제를 수정했습니다.",
                ],
            ),
            (
                "1.0.83",
                "2026-12-12",
                [
                    "수정: ⌘Z 실행 취소가 방금 한 별점·채택 표시·태그·회전 작업을 건너뛰고 이전에 삭제한 사진부터 복구하던 문제를 고쳤습니다. 이제 뷰어와 워크벤치 모두 최근 작업을 시간순으로 ⌘Z 실행 취소 및 ⇧⌘Z 다시 실행하며, 편집 메뉴에 정확히 어떤 작업이 취소되는지 표시됩니다.",
                    "신규: 폴더로 내보내기, 별점별 폴더 분류, 형식 일괄 변환 시 처리 장수·진행률(%)·현재 파일 이름과 취소 버튼(또는 Esc 중단)을 보여 주는 실시간 진행률 시트가 표시됩니다.",
                    "신규: 설정 › 보기 › 등급에 '같은 별점 키를 다시 누르면 별점 해제' 옵션을 추가했습니다(기존 동작 유지를 위해 기본 켜짐). 이 옵션을 끄면 같은 별점 키를 실수로 여러 번 눌러도 별점이 지워지지 않으며, 해제는 0점 단축키나 ⌘Z로 할 수 있습니다.",
                ],
            ),
            (
                "1.0.82",
                "2026-12-11",
                [
                    "개선: 사진이 매우 많은 폴더(내장 드라이브 10,000장 초과, 외장 드라이브 3,000장 초과)에서는 워크벤치를 열자마자 눈 감음·흐림·연사 검사를 시작하지 않으며, ⌘F를 눌러도 모든 사진의 텍스트 인식을 즉시 돌리지 않습니다. 먼저 사용자에게 물어 필터링된 사진만 검사하거나 전체 검사를 고를 수 있으며, 검사는 백그라운드에서 진행되어 그사이에도 필터링·별점·탐색을 그대로 이어 갈 수 있고 완료 시 알림을 띄웁니다.",
                    "개선: 100,000장을 훌쩍 넘는 폴더를 워크벤치에서 여는 속도가 크게 빨라졌습니다. 170,000장 폴더가 기존 약 10초에서 멈춤 없이 약 2초 만에 첫 사진을 표시하며, 프로젝트 목록의 전체 장수와 채택 장수도 빠르게 나타납니다.",
                    "개선: 이미 한 번 검사한 폴더를 워크벤치에서 다시 열 때 더 빠르게 열립니다.",
                ],
            ),
            (
                "1.0.81",
                "2026-12-10",
                [
                    "신규: 날짜 범위 필터링. 메뉴의 '날짜 범위…'(단축키 ⇧D)로 수정일·생성일·추가된 날짜 기준 원하는 기간의 사진만 걸러 볼 수 있으며, 오늘·최근 7일·최근 30일·올해 프리셋을 제공합니다. 100,000장이 넘는 폴더에서도 결과가 즉시 나타나며 단축키는 설정에서 변경할 수 있습니다.",
                ],
            ),
        ],
    }

    extra_guides = [
        # 1. mac-preview-next-image
        {
            "path": "/ko/guides/mac-preview-next-image/",
            "short": "맥 미리보기 다음 사진 넘기기",
            "title": "맥 미리보기(Preview)에서 다음 사진 넘기는 3가지 방법 (방향키 해결)",
            "title_suffix": True,
            "desc": (
                "맥 미리보기(Preview)에서 방향키로 다음 사진이 안 넘어가나요? "
                "Finder ⌘A + ⌘↓, 훑어보기(Space), 그리고 한 번 더블클릭으로 폴더 전체를 넘기는 무료 Flipic Lens까지 3가지 해결법을 정리했습니다."
            ),
            "summary": "미리보기가 한 장에서 멈추는 이유와 맥·맥북에서 방향키로 다음 사진 보는 3가지 방법",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>Finder에서 사진 한 장만 더블클릭하면 macOS 기본 미리보기(Preview)가 그 파일 하나만 열기 때문에 "
                "키보드 방향키를 눌러도 다음 사진으로 넘어가지 않습니다. 지금 당장 맥 미리보기에서 다음 사진을 보려면 "
                "Finder에서 사진을 먼저 전체 선택(<kbd>⌘A</kbd>)한 뒤 <kbd>⌘↓</kbd>를 눌러 열어야 합니다. "
                "윈도우 사진 뷰어나 꿀뷰처럼 사진 한 장만 더블클릭하고 <kbd>←</kbd> <kbd>→</kbd> 방향키로 폴더 전체를 넘기고 싶다면 "
                '<a href="/ko/">Flipic Lens</a> 같은 폴더 인식형 사진 뷰어를 쓰는 편이 훨씬 편합니다.</p>\n'
                "<table><thead><tr><th>방법</th><th>여는 법</th><th>다음 사진 단축키</th><th>1번 클릭으로 폴더 전체 탐색?</th></tr></thead><tbody>\n"
                "<tr><td>미리보기 (파일 1개)</td><td>사진 1장 더블클릭</td><td>없음 (파일 1개만 열림)</td><td>불가</td></tr>"
                "<tr><td>미리보기 (여러 파일)</td><td>Finder에서 <kbd>⌘A</kbd> 후 <kbd>⌘↓</kbd></td><td><kbd>→</kbd> / <kbd>↓</kbd> 또는 <kbd>Page Down</kbd></td><td>선택한 파일만</td></tr>"
                "<tr><td>훑어보기 (Quick Look)</td><td>Finder에서 파일 선택 후 <kbd>Space</kbd></td><td><kbd>←</kbd> <kbd>→</kbd> (목록 보기에서는 <kbd>↑</kbd> <kbd>↓</kbd>)</td><td>Finder 선택 범위만</td></tr>"
                '<tr><td><a href="/ko/">Flipic Lens</a> (무료)</td><td>사진 아무거나 1장 더블클릭</td><td><kbd>←</kbd> <kbd>→</kbd> 또는 트랙패드 두 손가락 스와이프</td><td>가능 (폴더 전체)</td></tr>'
                "</tbody></table>\n"
                "<h2>1. 맥 미리보기(Preview)에서 다음 사진으로 넘기는 법</h2>\n"
                "<p>미리보기는 한 창에 여러 장을 함께 열었을 때만 다음 사진으로 이동할 수 있습니다.</p>\n"
                "<ol>"
                "<li>Finder에서 사진이 들어 있는 폴더를 엽니다.</li>"
                "<li><kbd>⌘A</kbd>를 눌러 폴더의 사진을 모두 선택합니다(원하는 사진만 <kbd>⌘</kbd>-클릭해도 됩니다).</li>"
                "<li><kbd>⌘↓</kbd>(또는 파일 › 열기)를 누르면 선택한 사진들이 사이드바 목록과 함께 미리보기 창 하나에 모두 열립니다.</li>"
                "<li><kbd>→</kbd>, <kbd>↓</kbd> 또는 <kbd>Page Down</kbd>으로 다음 사진, <kbd>←</kbd>, <kbd>↑</kbd> 또는 <kbd>Page Up</kbd>으로 이전 사진으로 이동합니다.</li>"
                "</ol>\n"
                "<p>팁: 여러 장을 선택해 열었는데 사진마다 새 창이 따로 뜬다면 <strong>미리보기 › 설정 › 이미지</strong>에서 "
                "<strong>같은 윈도우에서 파일 그룹 열기</strong>를 선택하세요. 다만 이 설정을 켜더라도 수백 장의 카메라 RAW 파일을 한꺼번에 열면 느려지고, "
                "폴더를 바꿀 때마다 매번 Finder로 돌아가 전체 선택을 반복해야 합니다.</p>\n"
                "<h2>macOS 미리보기에서 방향키가 안 먹는 이유</h2>\n"
                "<p>Apple은 미리보기를 폴더 사진 뷰어가 아니라 문서 열람 및 마크업 도구로 설계했습니다. "
                '<a href="https://support.apple.com/guide/preview/cpprvw0003/mac">Apple 미리보기 키보드 단축키 안내</a>에 따르면 '
                "위·아래 방향키는 사이드바 썸네일을 이동하고 <kbd>Page Down</kbd>은 해당 창 안의 다음 이미지로 넘어갑니다. "
                "파일 하나만 열었을 때는 사이드바에 다음 이미지가 없으므로 방향키를 눌러도 아무 동작이 일어나지 않습니다"
                '(<a href="https://macmost.com/use-quick-look-instead-of-preview-to-view-files.html">MacMost</a>).</p>\n'
                "<h2>2. 미리보기 열지 않고 다음 사진 보기 (훑어보기 / Quick Look)</h2>\n"
                "<p>macOS 기본 기능인 훑어보기(Quick Look)를 쓰면 미리보기 앱을 띄우지 않고도 빠르게 훑어볼 수 있습니다.</p>\n"
                "<ol>"
                "<li>Finder에서 첫 번째 사진을 클릭합니다(또는 <kbd>⌘A</kbd>로 폴더 전체 선택).</li>"
                "<li><kbd>Space</kbd>를 눌러 훑어보기 창을 엽니다.</li>"
                "<li><kbd>←</kbd> <kbd>→</kbd> 키(Finder 목록 보기에서는 <kbd>↑</kbd> <kbd>↓</kbd>)로 폴더의 다음 사진을 확인합니다.</li>"
                "<li><kbd>Space</kbd> 또는 <kbd>Esc</kbd>를 눌러 창을 닫습니다.</li>"
                "</ol>\n"
                '<p><a href="https://support.apple.com/guide/mac-help/view-and-edit-files-with-quick-look-mh14119/mac">Apple 훑어보기 가이드</a>에서도 '
                "가벼운 확인용으로는 빠르지만, 마우스 휠 확대 대신 <kbd>⌘+</kbd> / <kbd>⌘-</kbd>를 써야 하고 "
                "별점, EXIF 정보 패널, 폴더 전체 필름스트립은 지원하지 않습니다.</p>\n"
                "<h2>3. 맥북에서 방향키와 트랙패드로 바로 넘기기 (Flipic Lens)</h2>\n"
                "<p>윈도우 사진 뷰어나 꿀뷰처럼 사진 한 장을 더블클릭하고 방향키로 다음 사진을 넘기며, 휠이나 핀치로 확대하고, "
                f'탈락 컷을 바로 지우는 흐름이 필요하다면 무료 오픈소스(약 {SIZE}) 네이티브 Mac 뷰어 <a href="/ko/">Flipic Lens</a>가 정확히 그 용도에 맞습니다.</p>\n'
                "<ul>"
                "<li><strong>맥·맥북 방향키 탐색:</strong> 폴더 안의 사진 아무거나 한 장만 더블클릭하면 <kbd>→</kbd>로 다음 사진, <kbd>←</kbd>로 이전 사진이 바로 넘어갑니다. <kbd>⌘A</kbd>로 전체 선택할 필요가 없습니다.</li>"
                "<li><strong>맥북 트랙패드 제스처:</strong> 두 손가락으로 왼쪽으로 쓸어 다음 사진, 오른쪽으로 쓸어 이전 사진으로 이동하며, 핀치 줌과 더블클릭(창 맞춤 ↔ 100%)을 지원합니다.</li>"
                "<li><strong>빠른 100% 초점 확인 &amp; 삭제:</strong> <kbd>0</kbd> 키를 누르고 있으면 포인터 위치를 즉시 100% 확대해 초점을 확인하고, 하단 필름스트립을 자유롭게 스크롤해 원하는 구간으로 건너뛰며, <kbd>⌘⌫</kbd>로 탈락 컷을 휴지통으로 보냅니다(<kbd>⌘Z</kbd>로 즉시 복구).</li>"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="34개 카메라의 RAW 파일 34장을 방향키로 빠르게 넘기는 Flipic Lens 화면" width="960" height="540" loading="lazy" decoding="async">'
                "<figcaption>실기 화면 녹화: 가져오기 없이 34개 서로 다른 카메라의 RAW 파일 34장을 → 키로 즉시 넘기는 모습.</figcaption></figure>\n"
                "<h3>Flipic Lens를 Mac 기본 사진 뷰어로 설정하기</h3>\n"
                "<p><strong>설정(<kbd>⌘,</kbd>) › 일반</strong>에서 <strong>기본 뷰어로 설정</strong>을 클릭하면 JPEG, HEIC, PNG, WebP, 카메라 RAW를 한 번에 연결할 수 있습니다. "
                "또는 Finder에서 사진을 Control-클릭한 뒤 <kbd>⌥</kbd> 키를 누른 채 <strong>항상 다음으로 열기 › Flipic Lens</strong>를 선택해도 됩니다. "
                "설정에서 <strong>Esc 또는 ⌘W로 윈도우 닫기</strong>를 켜 두면 <kbd>Esc</kbd> 한 번으로 곧장 Finder로 돌아옵니다.</p>\n"
                '<p>윈도우에서 맥으로 넘어와 꿀뷰나 윈도우 사진 뷰어 같은 앱을 찾고 있다면 <a href="/ko/guides/irfanview-for-mac/">맥용 IrfanView · 꿀뷰 무료 대안 가이드</a>도 함께 확인해 보세요.</p>'
            ),
            "howto": [
                "Finder에서 폴더 안의 이미지 파일 아무거나 한 장을 더블클릭해 Flipic Lens로 엽니다.",
                "오른쪽 방향키(→)를 누르거나 맥북 트랙패드에서 두 손가락으로 왼쪽으로 스와이프해 다음 사진으로 이동합니다.",
                "0 키를 누른 채 포인터 위치의 100% 초점을 확인하고, 키에서 손을 떼어 창 맞춤으로 돌아옵니다.",
                "탈락 사진은 ⌘⌫로 휴지통에 보내고, 작업을 마치면 Esc로 Finder로 돌아갑니다.",
            ],
            "faq": [
                (
                    "맥 미리보기(Preview)에서 다음 사진으로 넘기려면 어떻게 해야 하나요?",
                    "Finder에서 먼저 ⌘A로 사진을 전체 선택한 뒤 ⌘↓를 눌러 하나의 미리보기 창에 띄우고 →, ↓ 또는 Page Down 키를 누르세요. 파일 한 장만 더블클릭하면 미리보기에서는 다음 사진으로 넘어가지 않습니다.",
                ),
                (
                    "macOS 미리보기 다음 사진 단축키는 무엇인가요?",
                    "여러 사진이 열린 미리보기 창에서는 →, ↓, Page Down으로 다음 사진, ←, ↑, Page Up으로 이전 사진으로 이동합니다. 단, 파일이 1개만 열려 있으면 어떤 키를 눌러도 넘어가지 않습니다.",
                ),
                (
                    "매번 전체 선택하지 않고 맥에서 다음 사진을 보는 방법은 없나요?",
                    "Finder에서 사진을 선택하고 Space를 눌러 훑어보기(Quick Look)로 방향키 이동을 하거나, Flipic Lens 같은 폴더 인식형 사진 뷰어를 기본 앱으로 지정해 한 번의 더블클릭만으로 ← → 전체 폴더 탐색을 쓰면 됩니다.",
                ),
                (
                    "맥북에서 다음 사진으로 넘기는 가장 편한 방법은 무엇인가요?",
                    "Finder에서 Space로 훑어보기를 켜고 방향키를 누르거나, Flipic Lens에서 사진 한 장을 더블클릭한 뒤 → 방향키 또는 맥북 트랙패드 두 손가락 왼쪽 스와이프로 넘기면 됩니다.",
                ),
                (
                    "미리보기에서 사진이 매번 새 창으로 따로 열릴 때는 어떻게 고치나요?",
                    "미리보기 › 설정 › 이미지에서 '같은 윈도우에서 파일 그룹 열기'를 선택한 다음, Finder에서 여러 사진을 선택해 ⌘↓로 열면 한 창에서 방향키로 넘길 수 있습니다.",
                ),
                (
                    "사진 한 장만 더블클릭해도 방향키가 되는 무료 Mac 사진 뷰어는 무엇인가요?",
                    "Flipic Lens는 무료 오픈소스(MIT) Mac 사진 뷰어로, JPEG·HEIC·PNG·카메라 RAW 중 아무 파일이나 한 장만 더블클릭해도 즉시 ← → 방향키로 폴더 전체를 넘길 수 있습니다.",
                ),
            ],
        },
        # 2. cull-before-lightroom
        {
            "path": "/ko/guides/cull-before-lightroom/",
            "short": "Lightroom 전 1차 사진 셀렉",
            "title": "Lightroom 가져오기 전에 먼저 셀렉하는 이유: 앱을 하나 더 쓰는 가치",
            "title_suffix": True,
            "desc": (
                "이미 Lightroom Classic을 쓰고 계신가요? Flipic Lens로 먼저 1차 셀렉을 끝내면 버릴 사진까지 카탈로그에 가져올 필요가 없고, "
                "XMP 별점을 그대로 유지한 채 채택 컷만 Lightroom으로 넘길 수 있습니다."
            ),
            "summary": "탈락 컷은 가져오지 말고 먼저 별점 셀렉 후 채택 컷만 카탈로그로",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>이미 Lightroom Classic을 쓰고 있다면 촬영본 전체를 카탈로그로 가져온 뒤 안에서 셀렉할 수도 있습니다. "
                "하지만 가져오기 단계에서 어차피 지울 사진까지 전부 카탈로그 레코드와 미리보기를 만들게 됩니다. "
                '<a href="/ko/">Flipic Lens</a>로 먼저 1차 셀렉을 하면 폴더를 그대로 열어 별점과 채택 표시를 끝낸 뒤 '
                "살릴 사진만 Lightroom으로 가져올 수 있습니다. Lightroom Classic 역시 인물·눈 선명도, 눈 뜸 여부, 노출을 점수화하는 "
                "Assisted Culling 기능을 제공하므로 카탈로그 안에서 선별해도 괜찮은 경우에는 좋은 선택입니다. "
                "버릴 사진으로 카탈로그가 무거워지는 것을 피하고 싶을 때는 1차 셀렉을 Flipic Lens에서, 보정과 카탈로그 관리를 Lightroom Classic에서 나누어 쓰는 편이 효율적입니다.</p>\n"
                "<table><thead><tr><th>항목</th><th>Lightroom Classic</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>가격 정책</td><td>구독제</td><td>무료; 선택형 일회성 Pro</td></tr>"
                "<tr><td>가져오기 / 라이브러리</td><td>카탈로그 가져오기 필수</td><td>가져오기·카탈로그 없음; 폴더 직접 읽기</td></tr>"
                "<tr><td>RAW 지원</td><td>Camera Raw 기반 RAW 현상</td><td>카메라 RAW 바로 열기; 0 키로 포인터 위치 100% 확대</td></tr>"
                "<tr><td>별점</td><td>카탈로그 메타데이터, XMP 또는 사이드카 기록</td><td>1~5점 표준 XMP 기록; RAW는 동명 .xmp 사이드카</td></tr>"
                "<tr><td>나란히 비교</td><td>2장 비교 보기(Compare), 다수 설문 보기(Survey)</td><td>C 키 2장, ⇧C 키 4장 확대·이동 동기화 비교</td></tr>"
                '<tr><td>눈 감음 / 흐림 / 연사</td><td>라이브러리 모듈 및 가져오기 창에서 Assisted Culling이 피사체·눈 선명도, 눈 뜸, 노출 점수화 (<a href="https://www.adobe.com/learn/lightroom-cc/web/ai-assisted-culling-lightroom">Adobe</a>)</td><td>지원: 정리 모드가 Mac에서 오프라인으로 연사·중복·눈 감음·흐림 그룹화</td></tr>'
                "<tr><td>지원 플랫폼</td><td>macOS 및 Windows</td><td>macOS 12 이상</td></tr>"
                "<tr><td>오픈소스</td><td>아니요</td><td>네 (MIT)</td></tr>"
                "</tbody></table>\n"
                "<h2>Lightroom Classic이 더 강한 영역</h2>\n"
                "<ul>"
                "<li><strong>보정과 RAW 현상.</strong> 현상(Develop) 패널, 부분 보정, 프리셋, 마스크 등 본격적인 Lightroom 보정 도구 전반.</li>"
                "<li><strong>장기 카탈로그 관리.</strong> 컬렉션, 키워드, 스마트 컬렉션, 작업 내역과 수년 치 라이브러리 통합 검색.</li>"
                "<li><strong>출력 파이프라인.</strong> 인쇄, 포토북, 슬라이드쇼, 웹 갤러리 및 내보내기 프리셋.</li>"
                "</ul>\n"
                "<p><strong>비교 및 설문 보기.</strong> 2장 비교 보기(Compare)와 여러 장을 모아 고르는 설문 보기(Survey)를 제공합니다.</p>\n"
                "<h2>Lightroom 앞단에서 Flipic Lens가 잘 맞는 이유</h2>\n"
                "<ul>"
                "<li><strong>탈락 컷을 카탈로그에 넣지 않음.</strong> 폴더를 열어 방향키로 바로 넘기므로 나중에 카탈로그에서 지워야 할 찌꺼기가 남지 않습니다.</li>"
                "<li><strong>초점 확인과 동기화 비교.</strong> 0 키로 포인터 위치를 100% 확대하고, C와 ⇧C로 2장·4장을 확대·이동 동기화 상태로 대조합니다.</li>"
                "<li><strong>Lightroom이 그대로 읽는 별점.</strong> 1~5점 별점은 표준 XMP로 저장되며 제조사 RAW에는 같은 이름의 <code>.xmp</code> 사이드카를 생성합니다. Lightroom Classic은 XMP 메타데이터와 사이드카를 그대로 읽어 들입니다.</li>"
                "</ul>\n"
                "<p><strong>정리 모드 및 대용량 외장하드 속도.</strong> 연사·중복·눈 감음·흐린 사진을 Mac에서 무료 오프라인으로 묶어 주며"
                "(초대용량 폴더는 스캔 전 먼저 물어보므로 필터링한 일부만 검사할 수 있습니다), 50,000장 exFAT 폴더를 1초 미만, "
                "170,000장 워크벤치 폴더를 약 2초 만에 엽니다.<br>"
                "<strong>프로젝트 그리드가 필요할 때만 Pro.</strong> 워크벤치는 촬영별 프로젝트 그리드, 파일 형식 + 별점 복합 필터, "
                "읽은 별점 수 기억(Lightroom에서 수정한 별점 자동 재읽기), RAW/JPG 포맷별 선택 내보내기, 6–9 컬러 라벨을 7일 체험 포함 일회성 구매로 제공합니다.</p>\n"
                "<h2>간단한 선(先)셀렉 워크플로</h2>\n"
                "<p>메모리 카드를 내장 SSD나 외장 exFAT 드라이브 폴더에 복사합니다. Flipic Lens로 폴더를 열고 필요하면 날짜 범위(<kbd>⇧D</kbd>)나 "
                "카메라 포맷으로 범위를 좁힌 뒤, 초점을 확인하고 별점(시간순 <kbd>⌘Z</kbd> 실행 취소 및 같은 별점 키 반복 해제 방지 옵션 지원)과 컬러 라벨을 매깁니다. "
                "실시간 진행률 바를 보며 채택 컷만—RAW만, JPG만, 또는 <code>.xmp</code> 포함 둘 다—내보낸 뒤 그 채택 컷만 Lightroom Classic으로 가져오세요. "
                '<a href="/ko/guides/cull-large-photo-folders-exfat-mac/">10만 장 · exFAT 외장하드 비교</a>와 '
                '<a href="/ko/guides/multi-camera-raw-jpg-culling-export-mac/">멀티 카메라 RAW+JPG 선택 내보내기 가이드</a>도 참고해 보세요.</p>\n'
                '<p>전체 도구 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>에서 볼 수 있습니다.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "셀렉을 하려면 모든 사진을 먼저 Lightroom으로 가져와야 하나요?",
                    "아니요. Flipic Lens에서 100,000장짜리 exFAT 외장하드 폴더까지 먼저 셀렉한 뒤 채택 컷만 내보내거나 Lightroom Classic으로 가져올 수 있습니다.",
                ),
                (
                    "Flipic Lens에서 매긴 별점을 Lightroom Classic이 그대로 읽나요?",
                    "네. Flipic Lens는 별점과 컬러 라벨을 표준 XMP로 기록하며 Lightroom Classic은 XMP 메타데이터와 동명 사이드카 파일을 그대로 읽습니다. Lightroom에서 별점을 수정해도 Flipic Lens가 자동으로 다시 반영합니다.",
                ),
                (
                    "JPEG와 HEIC 파일에도 똑같이 적용되나요?",
                    "네. Flipic Lens는 JPEG·HEIC·TIFF에는 파일 내부 메타데이터로 별점을 기록하고, 제조사 RAW 파일에는 동명 .xmp 사이드카를 사용합니다.",
                ),
                (
                    "채택한 사진은 기존처럼 Lightroom에서 보정할 수 있나요?",
                    "네. 채택 컷만 Lightroom으로 가져오거나, Flipic Lens 설정에서 Lightroom을 외부 편집기로 지정해 두고 현재 사진에서 ⌘E를 눌러 바로 열 수 있습니다.",
                ),
            ],
        },
        # 3. cull-photos-on-mac
        {
            "path": "/ko/guides/cull-photos-on-mac/",
            "short": "Mac 행사 사진 셀렉 워크플로",
            "title": "Mac에서 수백 장의 행사·스냅 사진을 빠르게 셀렉하는 방법",
            "title_suffix": True,
            "desc": (
                "Mac에서 빠르게 사진 셀렉하는 실전 루틴: 연사·눈 감음·흔들린 컷을 자동으로 걸러내고 "
                "1~5 키로 별점을 매긴 뒤 채택 컷만 Lightroom이나 Photoshop으로 넘기세요."
            ),
            "summary": "명백한 탈락 컷을 먼저 덜어내고, 별점을 매겨 편집기로 넘기는 3단계",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>행사나 웨딩·스냅 촬영 후 시간이 가장 오래 걸리는 단계는 보정이 아니라 수백 장 속에서 쓸 만한 50장을 골라내는 셀렉 과정입니다. "
                '아래 3단계 워크플로는 카탈로그 가져오기 없이 <a href="/ko/">Flipic Lens</a> 하나로 끝낼 수 있습니다.</p>\n'
                "<h2>1. 명백한 탈락 컷은 앱이 먼저 골라내게 하기</h2>\n"
                "<p>Flipic Lens에서 촬영 폴더를 열고 <kbd>⇧⌘K</kbd>를 눌러 정리 모드(Cleanup Mode)를 실행합니다. "
                "Mac에서 직접 모든 사진을 오프라인으로 분석해 비슷한 연사, 완전 중복 사진, 눈 감은 컷, 흔들리거나 초점이 나간 사진을 묶어 주고 "
                "각 연사 묶음에서 눈을 뜨고 가장 선명한 컷을 추천해 줍니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}cleanup-en.webp" alt="연사 사진을 묶고 선명한 채택 후보를 추천하는 Flipic Lens 정리 모드 화면" width="1440" height="967" loading="lazy" decoding="async">'
                "<figcaption>눈을 감은 것으로 감지된 얼굴에 테두리가 표시되며, Space 키로 크게 확대해 확인할 수 있습니다.</figcaption></figure>\n"
                "<p>'휴지통으로 이동'을 직접 누르기 전에는 어떤 파일도 삭제되지 않으며, 실수로 지웠더라도 <kbd>⌘Z</kbd>로 즉시 되돌릴 수 있습니다. "
                "자동 판정이 완벽할 수는 없으므로 삭제 전 한 번씩 눈으로 확인하세요.</p>\n"
                "<h2>2. 방향키로 넘기며 별점 매기기</h2>\n"
                "<p>남은 사진을 <kbd>→</kbd> 키로 넘기며 <kbd>1</kbd>~<kbd>5</kbd> 키로 별점을 부여합니다"
                '(맥 미리보기에서 방향키가 한 장에서 멈춘다면 <a href="/ko/guides/mac-preview-next-image/">맥 미리보기 다음 사진 넘기는 방법</a>을 참고하세요). '
                "인물의 얼굴에 포인터를 올린 채 <kbd>0</kbd> 키를 누르면 그 지점이 즉시 100%로 확대되어 초점을 바로 확인할 수 있습니다. "
                "슬라이드쇼를 틀어 두고 마음에 드는 컷에서 클릭해 일시정지한 뒤 별점을 매기고 다시 클릭해 이어서 보는 방법도 편합니다.</p>\n"
                "<p>별점은 표준 XMP로 기록됩니다. JPEG와 HEIC는 파일 내부에 저장되고 제조사 RAW는 같은 이름의 <code>.xmp</code> 사이드카에 기록되어 원본 RAW 파일은 전혀 건드리지 않습니다.</p>\n"
                "<h2>3. 채택 컷만 보정 앱으로 넘기기</h2>\n"
                "<p>설정에서 Lightroom, Photoshop 또는 Capture One을 외부 편집기로 지정해 두면 "
                "사진 위에서 <kbd>⌘E</kbd>를 눌러 바로 열 수 있습니다(같은 이름의 RAW가 JPEG 옆에 있으면 RAW를 우선 엽니다). "
                "Lightroom은 가져오기 단계에서 XMP 별점을 그대로 읽어 들이므로 곧바로 별점 필터로 채택 컷만 모아 보정을 시작할 수 있습니다.</p>\n"
                '<p>비슷한 연사 2장이나 4장을 나란히 놓고 고르는 방법은 <a href="/ko/guides/compare-photos-side-by-side-mac/">Mac에서 비슷한 사진 나란히 비교하기</a> 가이드를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 촬영 폴더를 열고 ⇧⌘K를 눌러 정리 모드(Cleanup Mode)를 실행합니다.",
                "자동으로 묶인 연사, 눈 감음, 흔들린 컷을 확인한 뒤 불필요한 사진을 휴지통으로 보냅니다.",
                "남은 사진을 방향키로 넘기며 0 키로 초점을 확인하고 1~5 키로 별점을 매깁니다.",
                "⌘E를 눌러 채택한 사진을 Lightroom이나 Photoshop에서 바로 엽니다.",
            ],
            "faq": [
                (
                    "정리 모드(Cleanup Mode)를 실행하면 사진이 자동으로 삭제되나요?",
                    "아니요. 정리 모드는 연사·중복·눈 감음·흐린 컷을 분류해 보여 줄 뿐이며, 사용자가 직접 '휴지통으로 이동'을 누르기 전에는 어떤 파일도 지워지지 않습니다. 삭제 후에도 ⌘Z로 복구할 수 있습니다.",
                ),
                (
                    "Flipic Lens에서 매긴 별점은 Lightroom이나 Capture One에서도 그대로 보이나요?",
                    "네. JPEG와 HEIC에는 파일 내부 표준 XMP로, 제조사 RAW에는 원본을 손대지 않는 동명 .xmp 사이드카로 저장되므로 Lightroom과 Capture One에서 별점을 바로 필터링할 수 있습니다.",
                ),
                (
                    "정리 모드와 별점, 외부 편집기 열기 기능은 무료인가요?",
                    "네. 정리 모드(⇧⌘K), 1~5점 XMP 별점, P 채택 표시, 2·4장 나란히 비교(C / ⇧C), 외부 편집기 열기(⌘E)는 모두 무료 오픈소스 핵심 기능입니다.",
                ),
            ],
        },
        # 4. fast-photo-viewer-external-hard-drive-mac
        {
            "path": "/ko/guides/fast-photo-viewer-external-hard-drive-mac/",
            "short": "외장하드 사진 빠르게 보기",
            "title": "Mac에서 외장하드 사진과 RAW가 느리게 열리는 이유와 해결법",
            "title_suffix": True,
            "desc": (
                "Mac에서 외장하드 사진과 카메라 RAW가 느리게 열리는 원인(HDD 스핀업, 서드파티 NTFS 드라이버, Spotlight, 풀 RAW 디코딩)과 "
                "내장 SSD 캐시 및 exFAT 최적화로 해결하는 방법을 정리했습니다."
            ),
            "summary": "외장하드 사진 탐색이 버벅이는 4가지 원인과 내장 SSD 캐시 해결법",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>외장 USB 하드 드라이브에 담긴 사진을 더블클릭했을 때 어떤 Mac 뷰어를 써도 몇 초씩 걸린다면 "
                "특정 앱만의 문제인 경우는 드뭅니다. 대부분 기계식 디스크의 물리적 특성, 파일 시스템 오버헤드, 백그라운드 인덱싱, "
                "그리고 USB 너머로 대용량 RAW 전체를 디코딩하는 과정이 겹쳐 발생합니다.</p>\n"
                "<h2>외장하드에서 모든 사진 뷰어가 느리게 느껴지는 4가지 이유</h2>\n"
                "<ul>\n"
                "<li><strong>HDD 스핀업과 낮은 랜덤 IOPS:</strong> 휴대용 외장 HDD는 몇 분만 쓰지 않아도 헤드를 파킹해 다시 깨어나는 데 3~8초가 걸리며, "
                "Mac 내장 SSD의 100,000+ IOPS에 비해 랜덤 IOPS가 약 80~150 수준에 불과합니다. 여러 스레드가 동시에 썸네일과 메타데이터를 읽으면 헤드가 쉴 새 없이 움직이며 속도가 급감합니다.</li>\n"
                "<li><strong>파일 시스템과 서드파티 NTFS 드라이버:</strong> macOS에서 서드파티 드라이버로 마운트한 NTFS 드라이브는 시스템 콜마다 큰 오버헤드가 붙습니다. "
                "exFAT 드라이브에서는 Finder 확장 속성을 조회할 때마다 숨겨진 <code>._*</code> AppleDouble 사이드카 파일을 찾느라 수천 번의 디스크 탐색(seek)이 발생합니다.</li>\n"
                "<li><strong>연결 직후 Spotlight(<code>mds_stores</code>) 인덱싱:</strong> 외장하드를 꽂자마자 macOS가 백그라운드에서 드라이브를 스캔해 USB 대역폭을 점유하는 경우가 많습니다.</li>\n"
                "<li><strong>USB 너머의 풀 RAW 디모자이크:</strong> 화면 크기에 맞춰 한 장만 보여 주면 되는데도 50~100 MB짜리 RAW 파일 전체를 USB로 읽어 풀 디코딩하면 장당 5~10초가 쉽게 걸립니다.</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens가 외장하드와 대용량 폴더를 가속하는 방식 (1.0.84 기준)</h2>\n"
                '<p>1.0.59~1.0.84에 걸쳐 <a href="/ko/">Flipic Lens</a>는 USB HDD, exFAT/NTFS 외장 드라이브, SD 카드, 네트워크 공유(SMB)를 위한 '
                "무료 외장 드라이브·대용량 폴더 파이프라인을 구축했습니다(일반 뷰어와 Pro 워크벤치 공통 적용).</p>\n"
                "<ol>\n"
                "<li><strong>exFAT / NTFS의 파일별 중복 경로 조회 제거 (1.0.77–1.0.84):</strong> "
                "exFAT·NTFS에서 파일 수에 비례해 제곱으로 느려지는 macOS 파일별 조회(<code>.skipsHiddenFiles</code>, 파일별 <code>statfs</code> 및 <code>faccessat</code>)를 제거했습니다. "
                "50,000장짜리 exFAT 폴더 목록 로딩이 뷰어와 워크벤치 모두 2분 이상에서 1초 미만으로 줄어들었으며, "
                "150,000장 폴더 안에서 사진 1장을 더블클릭하면 0.2~0.3초 만에 첫 사진이 먼저 뜨고 나머지 목록은 백그라운드에서 합류합니다.</li>\n"
                "<li><strong>영구 내장 SSD 미리보기 캐시(500 MB LRU) 및 별점 기억:</strong> "
                "화면 크기 미리보기(최대 2560px)와 썸네일을 Mac 내장 SSD의 <code>~/Library/Caches</code>에 저장합니다(상한 500 MB, 오래된 항목부터 자동 정리). "
                "1.0.84부터는 워크벤치가 읽은 별점도 기억해 다시 열 때 1~5★ 장수가 즉시 표시되며, Lightroom이나 Bridge에서 수정한 파일은 자동으로 다시 읽어 옵니다. 100% 확대 시에는 항상 원본 파일을 읽습니다.</li>\n"
                "<li><strong>POSIX 순차 읽기 + 4 MB RAW 앞부분 스캔 + 0바이트 읽기 폴백:</strong> "
                "RAW 파일 앞 4 MB에서 내장 카메라 미리보기를 추출하고, 느린 볼륨별로 I/O를 직렬화해 현재 보고 있는 사진이 항상 최우선으로 읽히게 하며, "
                "최신 macOS에서 exFAT 드라이브가 0으로 채워진 캐시 데이터를 반환할 경우 <code>F_NOCACHE</code>로 자동 재시도합니다(1.0.80).</li>\n"
                "<li><strong>초대용량 폴더 스캔 전 확인 (1.0.82):</strong> "
                "외장 드라이브 3,000장 초과(내장 드라이브 10,000장 초과) 폴더에서는 워크벤치와 <kbd>⌘F</kbd>가 눈 감음·흐림·연사 또는 OCR 스캔을 자동으로 돌리기 전에 먼저 물어봅니다. "
                "덕분에 별점이나 날짜 범위(<kbd>⇧D</kbd>)로 좁혀 놓은 일부 사진만 골라 검사할 수 있습니다.</li>\n"
                "</ol>\n"
                "<h2>macOS 시스템 쪽에서 함께 점검하면 좋은 3가지</h2>\n"
                "<ul>\n"
                "<li><strong>Mac 전용 작업 드라이브라면 APFS 사용:</strong> 디렉터리 열거와 메타데이터 조회 속도가 exFAT나 NTFS보다 압도적으로 빠릅니다.</li>\n"
                "<li><strong>Mac+Windows 공용 드라이브는 서드파티 NTFS 대신 exFAT 권장:</strong> exFAT는 두 OS 모두 기본 지원하므로 FUSE 브리지 오버헤드가 없습니다.</li>\n"
                "<li><strong>보관용 외장 HDD는 Spotlight 제외:</strong> 자주 검색하지 않는 아카이브 드라이브를 시스템 설정 › Spotlight › 검색 개인정보 보호에 추가해 두면 연결 직후 <code>mds_stores</code>가 뷰어와 대역폭을 다투지 않습니다.</li>\n"
                "</ul>\n"
                '<p>초대용량 외장하드에서의 도구별 비교는 <a href="/ko/guides/cull-large-photo-folders-exfat-mac/">10만 장 이상 대용량 폴더 &amp; exFAT 외장하드 Mac 사진 뷰어 비교</a>에서, '
                '실제 측정 데이터는 <a href="/ko/guides/mac-photo-viewer-benchmark/">재현 가능한 속도·메모리 벤치마크</a>에서, '
                'RAW 셀렉 기본기는 <a href="/ko/guides/view-raw-files-mac/">Mac에서 RAW 파일 빠르게 보는 방법</a>에서 확인하세요.</p>'
            ),
            "howto": [
                "Flipic Lens를 1.0.84 이상으로 업데이트하고 설정 › 보기 › 외장 드라이브에서 내장 SSD 캐시가 켜져 있는지 확인합니다(기본 켜짐).",
                "외장하드 폴더(50,000~170,000장 포함)를 엽니다. Flipic Lens가 파일별 불필요한 탐색 없이 목록을 불러오고 4 MB RAW 앞부분 스캔으로 첫 사진을 표시하며 Mac SSD에 미리보기를 캐시합니다.",
                "나중에 폴더를 다시 열거나 드라이브를 재연결하면 내장 SSD 캐시와 기억된 워크벤치 별점으로 빠르게 탐색합니다. 100% 초점 확인은 0 키를 누르면 원본에서 바로 읽습니다.",
                "선택 사항으로 macOS 시스템 설정 › Spotlight › 검색 개인정보 보호에 보관용 외장 HDD를 추가합니다.",
            ],
            "faq": [
                (
                    "외장 드라이브 캐시가 Mac 내장 SSD 용량을 계속 차지하나요?",
                    "아니요. macOS 표준 Caches 폴더에 저장되며 상한은 500 MB입니다. 용량이 차면 가장 오래 쓰지 않은 미리보기부터 자동으로 비워 400 MB 수준으로 유지하며, 설정 › 보기에서 현재 사용량을 확인하거나 언제든 캐시를 비울 수 있습니다.",
                ),
                (
                    "외장하드를 뽑았다가 다시 연결해도 캐시가 유지되나요?",
                    "네. 볼륨 UUID(FAT/exFAT에서는 볼륨 이름 + 용량), 상대 경로, 파일 크기, 수정 시간을 캐시 키로 사용하므로 재연결해도 그대로 히트하며, 외부 앱에서 수정한 사진은 자동으로 갱신됩니다.",
                ),
                (
                    "캐시를 켜면 100% 확대 화질이 떨어지지 않나요?",
                    "아니요. 캐시된 미리보기(최대 2560px)는 창 맞춤 탐색에만 쓰이며, 0 키를 누르거나 100%로 확대하면 항상 드라이브의 원본 전체 해상도 파일을 직접 디코딩합니다.",
                ),
                (
                    "외장 드라이브 SSD 캐시는 Pro 유료 기능인가요?",
                    "아니요. 무료 기능이며 웹사이트 배포 버전과 Mac App Store 버전 모두에 기본 포함되어 있습니다.",
                ),
            ],
        },
        # 5. mac-photo-viewer-benchmark
        {
            "path": "/ko/guides/mac-photo-viewer-benchmark/",
            "short": "속도 및 메모리 벤치마크",
            "title": "Flipic Lens 속도·메모리 벤치마크 (내 Mac에서 직접 재현 가능)",
            "title_suffix": True,
            "desc": (
                "Flipic Lens 1.0.59의 24 MP JPEG 50장 실측 --bench 결과와 1.0.76–1.0.84 exFAT 5만~17만 장 측정치: "
                "첫 사진 열기, 고속 방향키 넘기기, 1:1 확대 지연, 메모리 사용량과 터미널 실행 명령어."
            ),
            "summary": "내장 --bench 플래그로 측정한 넘기기 지연, 메모리 사용량 및 실행 명령어",
            "published": "2026-11-22",
            "updated": UPDATED,
            "body": (
                "<p>속도가 빠르다는 문구는 쓰기 쉽지만 검증하기는 어렵습니다. Flipic Lens는 내장 <code>--bench</code> 플래그를 제공하므로 "
                "내 Mac과 내 촬영 폴더에서 첫 사진 열기 지연, 고속 방향키 넘기기, 1:1 확대 멈춤 시간, 메모리 사용량을 직접 측정해 볼 수 있습니다.</p>\n"
                "<h2>1.0.59 기준 측정 결과 (2026-11-22)</h2>\n"
                "<p><strong>하드웨어:</strong> Apple M5 Pro · 64 GB RAM · macOS 26.3.1 · Flipic Lens 1.0.59 (유니버설 arm64 + x86_64)<br>\n"
                "<strong>데이터셋:</strong> 내장 SSD에 저장된 서로 다른 6000×4000 (24 MP) JPEG 50장</p>\n"
                "<table><thead><tr><th>항목</th><th>측정값</th><th>비고</th></tr></thead><tbody>\n"
                "<tr><td>설치 파일 크기 (DMG)</td><td>약 11.9 MB</td><td>유니버설 바이너리 (Apple Silicon + Intel) + 14개 언어</td></tr>\n"
                "<tr><td>첫 사진 열기 (<code>firstOpen</code>)</td><td>50 ms</td><td>폴더 열기부터 선명한 첫 프레임 화면 표시까지</td></tr>\n"
                "<tr><td>방향키 연속 누르기 (40스텝)</td><td>p50 = 1 ms · max = 2 ms</td><td>40/40 선명한 표시, <code>blankSamples = 0</code></td></tr>\n"
                "<tr><td>일반 속도 넘기기 (<code>slowNav</code>)</td><td>p50 = 2 ms · max = 4 ms</td><td>단일 레인 백그라운드 프리페치 히트</td></tr>\n"
                "<tr><td>1:1 등배 확대 메인 스레드 지연</td><td>메인 스레드 최대 17 ms</td><td>오프스레드 디코딩 후 IOSurface 적용 (6000px 백킹)</td></tr>\n"
                "<tr><td>물리 메모리 사용량</td><td>열기 167 MB → 탐색 245–302 MB → 1:1 최대 579 MB</td><td>캐시 상한이 Mac RAM 용량에 맞춰 자동 조절됨 (8 GB / 16 GB Mac에서는 더 낮음)</td></tr>\n"
                "</tbody></table>\n"
                "<h2>대용량 폴더 &amp; exFAT 외장하드 측정 결과 (1.0.76–1.0.84, 2026년 12월)</h2>\n"
                "<table><thead><tr><th>시나리오</th><th>개선 전</th><th>1.0.84+</th><th>변경 내용</th></tr></thead><tbody>\n"
                "<tr><td>exFAT 볼륨 48,000–50,000장 (뷰어 + 워크벤치)</td><td>~155초 (2분 이상)</td><td><strong>1초 미만 (~0.34초)</strong></td><td>exFAT / NTFS 파일별 제곱 경로 조회 제거</td></tr>\n"
                "<tr><td>150,000장 폴더에서 사진 1장 더블클릭</td><td>~11초 (내장 SSD)</td><td><strong>첫 사진 0.2–0.3초</strong></td><td>클릭한 사진을 먼저 띄우고 전체 폴더는 백그라운드 합류</td></tr>\n"
                "<tr><td>Pro 워크벤치 170,000장 폴더 열기</td><td>~10초</td><td><strong>첫 사진 약 2초</strong></td><td>비동기 폴더 열거 + 눈 감음/흐림/OCR 스캔 전 확인</td></tr>\n"
                "<tr><td>4 TB USB 외장 HDD (exFAT) 콜드 리드 및 재열기</td><td>콜드 20초 / RAW 17회 읽기</td><td><strong>콜드 14초 / 1회 읽기</strong></td><td>PNG·PSD·RAW 미리보기를 500 MB 내장 SSD LRU에 캐시</td></tr>\n"
                "<tr><td>워크벤치 재열기 시 별점 장수 표시</td><td>폴더 전체 재스캔</td><td><strong>즉시 표시</strong></td><td>읽은 별점 기억; Lightroom/Bridge에서 바꾼 파일만 재읽기</td></tr>\n"
                "</tbody></table>\n"
                "<h2>솔직한 한계와 측정 전제</h2>\n"
                "<ul>\n"
                "<li>위 기본 수치는 내장 SSD와 24 MP 합성 JPEG 기준입니다. 45~60 MP 대용량 카메라 RAW(ARW/RAF/CR3), 구형 Intel Mac, USB 외장 HDD에서는 수치가 달라집니다.</li>\n"
                "<li>8 GB·16 GB Mac에서는 미리보기와 원본 캐시가 물리 메모리 비율에 맞춰 자동 제한되며(미리보기 <code>mem/48</code>, 원본 <code>mem/24</code>), macOS 메모리 압박 시 먼 프레임부터 즉시 해제합니다.</li>\n"
                '<li>외장 USB 드라이브와 SD 카드 최적화 원리는 <a href="/ko/guides/fast-photo-viewer-external-hard-drive-mac/">500 MB 내장 SSD 캐시로 외장하드를 가속하는 방법</a>을 참고하세요.</li>\n'
                "</ul>\n"
                "<h2>내 사진 폴더로 직접 재현해 보기</h2>\n"
                "<p>Flipic Lens를 설치한 뒤 터미널에서 아래 명령어를 실행하세요(폴더 경로는 본인의 사진 폴더로 지정).</p>\n"
                '<pre><code>"/Applications/Flipic Lens.app/Contents/MacOS/Flipic" --bench ~/Pictures/your-folder</code></pre>\n'
                "<p>폴더를 열어 40스텝 고속 넘기기, 일반 넘기기, 1:1 확대를 수행한 뒤 <code>BENCH</code> 요약을 출력하고 어떤 파일도 수정하지 않고 종료합니다.</p>\n"
                '<p>최신 최적화 내역은 <a href="/ko/changelog/">업데이트 내역</a>에서, 초대용량 드라이브 비교는 '
                '<a href="/ko/guides/cull-large-photo-folders-exfat-mac/">10만 장 · exFAT 외장하드 비교</a>에서, '
                '전체 도구 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>에서 확인하세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "경쟁 앱과 나란히 비교한 벤치마크 막대 그래프를 올리지 않는 이유는 무엇인가요?",
                    "사진 뷰어마다 썸네일 데이터베이스 유무, 캐시 상태, 내장 미리보기 표시 여부와 풀 RAW 디모자이크 방식이 크게 달라 제작사가 직접 만든 경쟁 비교 차트는 왜곡되기 쉽습니다. Flipic Lens는 정확한 조건과 함께 내 Mac에서 직접 검증할 수 있는 --bench 실측값만 공개합니다.",
                ),
                (
                    "8 GB RAM 맥북 에어에서도 무리 없이 돌아가나요?",
                    "네. 미리보기와 전체 해상도 캐시가 시스템 메모리 크기에 맞춰 자동으로 줄어들며(8 GB Mac 기준 미리보기 상한 약 170 MB), 원본 전체 해상도 이미지는 확대할 때만 디코딩하고 최대 2장만 유지합니다.",
                ),
            ],
        },
        # 6. open-source-image-viewers-mac
        {
            "path": "/ko/guides/open-source-image-viewers-mac/",
            "short": "오픈소스 Mac 사진 뷰어",
            "title": "오픈소스 Mac 사진 뷰어 7선 비교 (2026)",
            "title_suffix": True,
            "desc": (
                "맥 미리보기(Preview)는 폴더 전체를 방향키로 넘기지 못합니다. "
                "2026년 11월 공식 사이트와 GitHub 기준으로 확인한 무료 오픈소스 Mac 이미지 뷰어 7종과 각 앱의 강점을 정리했습니다."
            ),
            "summary": "현재 활발히 유지되는 오픈소스 뷰어 7종, 추천 대상, 그리고 피해야 할 2종",
            "published": "2026-11-01",
            "updated": UPDATED,
            "body": (
                "<p>macOS 기본 미리보기는 함께 선택한 파일 사이에서만 이동하므로 사진 한 장을 더블클릭한 뒤 폴더의 나머지 사진을 방향키로 넘길 수 없습니다. "
                "아래에 소개하는 뷰어들은 이 문제를 해결하며 모두 오픈소스입니다. "
                "모든 내용은 2026년 11월 각 프로젝트의 공식 사이트, GitHub 릴리스, 라이선스를 기준으로 확인했으며 최신 버전은 각 프로젝트 페이지에서 확인하세요.</p>\n"
                "<h2>추천 오픈소스 Mac 사진 뷰어 7종</h2>\n"
                "<table><thead><tr><th>뷰어</th><th>라이선스</th><th>잘 맞는 사용자</th></tr></thead><tbody>\n"
                "<tr><td>Flipic Lens</td><td>MIT</td><td>윈도우 뷰어·꿀뷰 같은 사용감을 원하는 Mac 사용자: 방향키 폴더 탐색, 0 키 100% 확대, XMP 별점·채택 표시 및 셀렉</td></tr>\n"
                "<tr><td>PicView</td><td>GPL-3.0</td><td>Mac과 Windows를 함께 쓰는 사용자; 카메라 RAW 포함 폭넓은 포맷 지원; <code>brew install picview</code></td></tr>\n"
                '<tr><td><a href="/ko/guides/flowvision-alternative/">FlowVision</a></td><td>GPL-3.0</td><td>폴더를 워터폴 그리드로 동영상과 함께 훑어보는 용도; 네이티브 Swift 앱</td></tr>\n'
                "<tr><td>qView</td><td>GPL-3.0</td><td>가장 미니멀한 선택: 사진과 제목 표시줄만 띄우고 방향키로 넘기기</td></tr>\n"
                "<tr><td>nomacs</td><td>GPL-3.0</td><td>Windows나 Linux에서 이미 쓰던 사용자; 기능이 풍부하고 LibRaw 기반 RAW 지원</td></tr>\n"
                "<tr><td>Oculante</td><td>MIT (일부 GPL)</td><td>빠른 속도와 가벼운 편집 기능을 함께 원하는 사용자; Rust로 작성</td></tr>\n"
                "<tr><td>ImageGlass</td><td>GPL-3.0</td><td>오랜 Windows ImageGlass 사용자; Mac 버전이 막 베타를 벗어났으며 macOS 14 + Apple Silicon 필요, Pro 기능은 유료</td></tr>\n"
                "</tbody></table>\n"
                "<h2>선택에서 제외해도 되는 2종</h2>\n"
                "<p>Phew는 FLIF 파일만 열 수 있으며 제작자가 유지보수 중단을 공지했습니다. "
                "Sequential의 유지보수 포크 역시 2024년 9월 이후 새 릴리스가 나오지 않았습니다.</p>\n"
                "<h2>오픈소스가 필수 조건이 아니라면</h2>\n"
                "<p>XnView MP는 개인·교육용 무료이며 500종 이상의 포맷과 강력한 일괄 변환·메타데이터 도구를 제공합니다. "
                "FastRawViewer(2대 기준 $23.99)는 RAW 데이터 자체를 렌더링해 센서 기준 히스토그램과 포커스 피킹을 보여 주는 RAW 셀렉 전문 도구입니다. "
                "Lyn($29.99)은 HDR과 RAW를 지원하는 깔끔한 유료 브라우저입니다.</p>\n"
                "<h2>용도별 선택 기준</h2>\n"
                "<ul>"
                '<li>사진 한 장만 더블클릭해 방향키로 폴더를 넘기고 싶다면: <a href="/ko/">Flipic Lens</a>, qView 또는 PicView. 그중 Flipic Lens가 IrfanView나 꿀뷰(Honeyview)의 조작감에 가장 가깝습니다.</li>'
                "<li>주로 RAW를 셀렉하며 센서 기준 히스토그램과 초점 분석이 핵심이라면: FastRawViewer.</li>"
                "<li>파일 정리와 포맷 변환까지 한 앱에서 해결하고 싶다면: XnView MP.</li>"
                '<li>그리드·워터폴 뷰로 한눈에 훑는 걸 선호한다면: <a href="/ko/guides/flowvision-alternative/">FlowVision</a>.</li>'
                "</ul>\n"
                "<p>안내: Flipic Lens는 이 웹사이트의 제작자가 개발한 앱입니다. 보기, 별점, 채택 표시, 필터링, 내보내기 기능은 무료이며 MIT 라이선스로 공개되어 있고, "
                "선택형 유료 Pro는 대부분의 일반 사용자에게는 꼭 필요하지 않은 대량 작업 도구를 추가합니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}filmstrip.webp" alt="Flipic Lens 하단 썸네일 필름스트립과 방향키 탐색 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>Flipic Lens: 사진 한 장을 더블클릭한 뒤 방향키로 폴더 전체를 넘깁니다.</figcaption></figure>\n"
                '<p>Photo Mechanic과 가벼운 뷰어 사이에서 고민 중이라면 <a href="/ko/guides/photo-mechanic-alternative-mac/">Mac용 Photo Mechanic 대안</a>을, '
                'RAW 열람 워크플로는 <a href="/ko/guides/view-raw-files-mac/">Mac에서 RAW 파일 빠르게 보는 방법</a>을, '
                '전체 제품군 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>를 확인해 보세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "무료 오픈소스이면서 사진 한 장 더블클릭으로 방향키 넘기기가 되는 Mac 뷰어는 무엇인가요?",
                    "Flipic Lens(MIT), qView(GPL-3.0), PicView(GPL-3.0) 모두 사진 한 장만 열어도 방향키로 폴더 전체를 탐색할 수 있습니다. 꿀뷰나 IrfanView 같은 조작감과 RAW 셀렉이 필요하다면 Flipic Lens가 가장 잘 맞습니다.",
                ),
                (
                    "오픈소스 Mac 사진 뷰어 중 카메라 RAW와 Lightroom 호환 XMP 별점을 지원하는 앱은?",
                    "Flipic Lens는 MIT 라이선스 무료 코어에서 ARW·CR3·NEF·RAF·DNG 등 카메라 RAW 열람, 0 키 100% 확대, 1~5점 XMP 별점(.xmp 사이드카)과 H/J/K/A 점검 오버레이를 모두 지원합니다.",
                ),
                (
                    "FlowVision과 Flipic Lens 중 어떤 오픈소스 뷰어를 고르는 게 좋을까요?",
                    "참고 이미지나 사진·동영상 혼합 폴더를 워터폴 그리드로 한눈에 훑는 용도라면 FlowVision(macOS 11+)이, 한 장씩 방향키로 넘기며 초점 확인과 RAW 셀렉을 하는 용도라면 Flipic Lens(macOS 12+)가 더 적합합니다.",
                ),
            ],
        },
        # 7. xnview-mp-alternative-mac
        {
            "path": "/ko/guides/xnview-mp-alternative-mac/",
            "short": "XnView MP vs Flipic Lens",
            "title": "XnView MP vs Flipic Lens: Mac 사진 뷰어 어떤 쪽이 맞을까?",
            "title_suffix": True,
            "desc": (
                "XnView MP는 방대한 포맷 지원, 일괄 변환 도구, 선택형 카탈로그를 Mac·Windows·Linux에서 제공합니다. "
                "Flipic Lens는 카탈로그 없이 폴더를 바로 열어 XMP 별점으로 셀렉하는 가벼운 Mac 전용 뷰어입니다."
            ),
            "summary": "포맷 호환·일괄 변환은 XnView MP, 빠르고 가벼운 폴더 셀렉은 Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>방대한 이미지 포맷 목록, 일괄 변환·일괄 이름 변경, 선택형 카탈로그를 갖춘 크로스 플랫폼 뷰어 겸 관리기가 필요하다면 XnView MP를 선택하세요. "
                '반대로 카탈로그 없이 폴더를 열어 방향키로 빠르게 넘기며 초점을 확인하고 촬영본을 셀렉하는 게 주 목적이라면 <a href="/ko/">Flipic Lens</a>가 훨씬 가볍고 간결합니다. '
                "포맷 변환과 아카이브 정리는 XnView MP에 맡기고, 1차 빠른 셀렉만 Flipic Lens로 나누어 쓰는 것도 좋은 조합입니다.</p>\n"
                "<table><thead><tr><th>항목</th><th>XnView MP</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>가격 정책</td><td>개인·교육·공공·비영리 무료; 기업 상업용 유료 라이선스</td><td>무료; 선택형 일회성 Pro</td></tr>"
                "<tr><td>가져오기 / 라이브러리</td><td>폴더 브라우저; 선택형 카탈로그</td><td>가져오기·카탈로그 없음; 폴더 직접 읽기</td></tr>"
                "<tr><td>RAW 지원</td><td>카메라 RAW 열람 (RAW 현상 모듈은 아님)</td><td>카메라 RAW 열기; 0 키로 포인터 위치 100% 확대</td></tr>"
                "<tr><td>별점</td><td>XMP 사이드카 지원, Lightroom·Bridge와 별점 교환</td><td>1~5점 표준 XMP 기록; RAW는 동명 .xmp 사이드카</td></tr>"
                "<tr><td>나란히 비교</td><td>Image Compare 최대 4장 비교</td><td>C 키 2장, ⇧C 키 4장 확대·이동 동기화 비교</td></tr>"
                "<tr><td>눈 감음 / 흐림 / 연사</td><td>공식 사이트에 미기재</td><td>지원: 정리 모드가 Mac에서 오프라인으로 연사·중복·눈 감음·흐림 그룹화</td></tr>"
                "<tr><td>지원 플랫폼</td><td>macOS, Windows, Linux</td><td>macOS 12 이상</td></tr>"
                "<tr><td>오픈소스</td><td>아니요</td><td>네 (MIT)</td></tr>"
                "</tbody></table>\n"
                "<h2>XnView MP가 더 강한 영역</h2>\n"
                "<ul>"
                "<li><strong>압도적인 포맷 지원 범위.</strong> 수많은 이미지와 카메라 RAW 포맷은 물론 PDF, DICOM 등 특수 포맷까지 엽니다.</li>"
                "<li><strong>강력한 일괄 처리 도구.</strong> 일괄 변환, 일괄 이름 변경과 XnConvert와 공유하는 배치 처리 모듈을 내장했습니다.</li>"
                "<li><strong>크로스 플랫폼과 선택형 카탈로그.</strong> macOS·Windows·Linux 모두 지원하며, 선택형 SQLite 카탈로그로 별점·라벨·키워드·메타데이터 검색이 가능합니다.</li>"
                "</ul>\n"
                "<p><strong>Image Compare.</strong> 한 화면에서 최대 4장의 이미지를 비교할 수 있습니다.</p>\n"
                "<h2>Flipic Lens가 잘 맞는 상황</h2>\n"
                "<ul>"
                "<li><strong>관리할 카탈로그가 없음.</strong> 폴더를 열자마자 방향키로 넘기기 시작하며 가져오기나 DB 관리가 전혀 필요 없습니다.</li>"
                "<li><strong>초점 확인과 동기화 비교.</strong> 0 키로 포인터 위치를 100% 확대하고, C와 ⇧C로 2장 또는 4장을 확대·이동 동기화 상태로 비교합니다.</li>"
                "<li><strong>표준 XMP 별점과 Finder 태그.</strong> 1~5점 별점은 표준 XMP(제조사 RAW는 동명 <code>.xmp</code> 사이드카)로 저장되며 P 채택 표시는 Finder 태그로 기록됩니다.</li>"
                "</ul>\n"
                "<p><strong>정리 모드.</strong> 비슷한 연사, 중복, 눈 감음, 흔들린 사진을 Mac에서 무료 오프라인으로 묶어 주며 삭제 여부는 사용자가 직접 결정합니다.<br>"
                f"<strong>가볍고 무료이며 로컬 중심.</strong> 약 {SIZE}, Mac MIT 오픈소스입니다. Pro는 7일 체험 포함 일회성 구매이며 워크벤치 그리드를 추가합니다.</p>\n"
                "<h2>두 앱을 함께 쓰는 방법</h2>\n"
                "<p>특수 포맷 변환, 복잡한 일괄 이름 변경, 카탈로그 검색, Mac·Windows 겸용 작업에는 XnView MP를 쓰고, "
                "폴더 하나에 집중해 빠르게 1차 셀렉을 끝낼 때는 Flipic Lens를 열어 보세요. "
                "두 앱 모두 XMP 별점을 기록하므로 사이드카를 깔끔하게 관리하려면 별점 부여 단계는 한쪽 앱으로 통일하는 것이 좋습니다.</p>\n"
                '<p>전체 도구 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>에서 볼 수 있습니다.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "XnView MP는 무료인가요?",
                    "개인, 교육, 공공기관 및 비영리 용도로는 무료입니다. 기업 내 상업적 사용에는 유료 라이선스가 필요합니다.",
                ),
                (
                    "XnView MP가 Flipic Lens보다 더 많은 파일 형식을 여나요?",
                    "네. XnView MP는 PDF, DICOM 및 수많은 카메라 RAW를 포함해 매우 넓은 포맷 지원 목록을 갖고 있습니다.",
                ),
                (
                    "XnView MP를 쓰려면 카탈로그를 꼭 사용해야 하나요?",
                    "아니요. 카탈로그 없이 폴더만 탐색할 수 있으며, 카탈로그는 대규모 컬렉션 검색을 위한 선택 기능입니다.",
                ),
                (
                    "XnView MP와 Flipic Lens를 함께 써도 되나요?",
                    "네. 포맷 변환과 아카이브 정리는 XnView MP로, 촬영 직후 빠른 폴더 셀렉은 Flipic Lens로 나누어 쓸 수 있습니다.",
                ),
            ],
        },
        # 8. apolloone-alternative
        {
            "path": "/ko/guides/apolloone-alternative/",
            "short": "ApolloOne vs Flipic Lens",
            "title": "ApolloOne vs Flipic Lens: Mac 네이티브 사진 뷰어 2종 비교",
            "title_suffix": True,
            "desc": (
                "ApolloOne은 가져오기 없이 메타데이터 편집, 스택, 분할 비교, HDR, 빠른 보정을 제공합니다. "
                "Flipic Lens는 정리 모드와 방향키 셀렉에 집중한 무료 오픈소스 Mac 사진 뷰어입니다."
            ),
            "summary": "메타데이터 편집·HDR·빠른 보정은 ApolloOne, 가벼운 1차 셀렉은 Flipic Lens",
            "published": "2026-11-08",
            "updated": UPDATED,
            "body": (
                "<p>가져오기 없이 전체 메타데이터 편집, IPTC 키워드, 분할 비교, 스택, HDR, 빠른 보정까지 지원하는 Mac 네이티브 뷰어를 원한다면 ApolloOne을 선택하세요. "
                '반대로 더 가볍고 무료인 오픈소스 앱으로 방향키 넘기기, 초점 확인, 별점 부여, 정리 모드에 집중하고 싶다면 <a href="/ko/">Flipic Lens</a>가 잘 맞습니다. '
                "메타데이터 편집과 간단한 보정은 ApolloOne으로, 1차 셀렉은 Flipic Lens로 나누어 쓸 수도 있습니다.</p>\n"
                "<table><thead><tr><th>항목</th><th>ApolloOne</th><th>Flipic Lens</th></tr></thead><tbody>"
                "<tr><td>가격 정책</td><td>무료 에디션; 유료 Max Edition (구독 또는 영구 라이선스)</td><td>무료; 선택형 일회성 Pro</td></tr>"
                "<tr><td>가져오기 / 라이브러리</td><td>가져오기 없음; 폴더 직접 읽기</td><td>가져오기·카탈로그 없음; 폴더 직접 읽기</td></tr>"
                "<tr><td>RAW 지원</td><td>RawBridge 엔진; RAW, HEIF, TIFF 등 지원</td><td>카메라 RAW 열기; 0 키로 포인터 위치 100% 확대</td></tr>"
                "<tr><td>별점</td><td>별점·컬러 라벨·Finder 태그를 XMP로 기록</td><td>1~5점 표준 XMP 기록; RAW는 동명 .xmp 사이드카</td></tr>"
                "<tr><td>나란히 비교</td><td>분할 보기(Split-view) 비교</td><td>C 키 2장, ⇧C 키 4장 확대·이동 동기화 비교</td></tr>"
                "<tr><td>눈 감음 / 흐림 / 연사</td><td>Auto-Stack 및 Focus Score; 눈 감음 감지는 공식 사이트에 미기재</td><td>지원: 정리 모드가 Mac에서 오프라인으로 연사·중복·눈 감음·흐림 그룹화</td></tr>"
                "<tr><td>지원 플랫폼</td><td>macOS</td><td>macOS 12 이상</td></tr>"
                "<tr><td>오픈소스</td><td>아니요</td><td>네 (MIT)</td></tr>"
                "</tbody></table>\n"
                "<h2>ApolloOne이 더 강한 영역</h2>\n"
                "<ul>"
                "<li><strong>메타데이터와 키워드 편집.</strong> EXIF·IPTC 전체 편집, 계층형 키워드, 코드 치환(Code Replacements)을 XMP로 기록합니다.</li>"
                "<li><strong>풍부한 보기 및 보정 기능.</strong> 탭·다중 창, 분할 비교, HDR 표시 및 내보내기, 동영상 재생, 비파괴 Quick Edit를 제공합니다.</li>"
                "<li><strong>연사 정리 기능.</strong> Stacks와 Auto-Stack이 연사를 썸네일 하나로 접어 주며 Focus Score로 선명도를 비교할 수 있습니다.</li>"
                "</ul>\n"
                "<p><strong>일괄 작업.</strong> 일괄 이름 변경과 포맷 변환이 기본 내장되어 있습니다.</p>\n"
                "<h2>Flipic Lens가 잘 맞는 상황</h2>\n"
                "<ul>"
                f"<li><strong>단순하고 가벼운 오픈소스.</strong> 약 {SIZE}, Mac MIT 오픈소스이며 가져오기와 카탈로그가 없습니다.</li>"
                "<li><strong>설정 없이 바로 시작하는 셀렉.</strong> 사진 한 장을 더블클릭해 방향키로 넘기고 0 키로 초점 확인, C·⇧C로 비교, 1~5로 별점, P로 채택 표시를 바로 끝냅니다.</li>"
                "<li><strong>표준 위치에 저장되는 별점과 표시.</strong> 별점은 표준 XMP(제조사 RAW는 동명 <code>.xmp</code> 사이드카)로 저장되고 P 채택 표시는 Finder 태그로 남습니다.</li>"
                "</ul>\n"
                "<p><strong>정리 모드.</strong> 연사·중복·눈 감음·흐린 사진을 Mac에서 무료 오프라인으로 묶어 주며 삭제 여부는 직접 결정합니다.<br>"
                "<strong>필요할 때만 Pro.</strong> 워크벤치는 프로젝트 그리드, 눈 자동 확대, 피사체·텍스트 검색 등을 7일 체험 포함 일회성 구매로 추가합니다.</p>\n"
                "<h2>두 앱을 함께 쓰는 방법</h2>\n"
                "<p>IPTC 편집, 키워드 입력, HDR 출력, 비파괴 빠른 보정이 필요할 때는 ApolloOne을 쓰고, "
                "폴더를 열어 1차 사진 셀렉에 집중할 때는 Flipic Lens를 열어 보세요. "
                "Flipic Lens는 파일에 저장된 IPTC 캡션을 읽고 자르기·수평 보정을 할 수 있지만 메타데이터를 직접 편집하거나 색상을 보정하지는 않습니다. "
                "두 앱 모두 XMP 별점을 기록하므로 사이드카를 깔끔하게 유지하려면 별점 작업은 한 앱에서 담당하는 편이 좋습니다.</p>\n"
                '<p>전체 도구 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>에서 확인하세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "ApolloOne은 무료인가요?",
                    "무료 에디션이 있습니다. 유료 업그레이드인 Max Edition은 14일 체험판을 제공하며 구독제와 영구 라이선스 중 선택할 수 있습니다.",
                ),
                (
                    "ApolloOne도 사진을 카탈로그로 가져오지 않나요?",
                    "네. 공식 소개에도 파일 하나도 가져오지 않고 바로 동작한다고 명시되어 있습니다.",
                ),
                (
                    "눈 감은 사진을 찾아 주는 앱은 어느 쪽인가요?",
                    "Flipic Lens의 정리 모드가 눈 감음, 흐림, 연사, 중복을 Mac에서 오프라인으로 묶어 줍니다. ApolloOne은 스택과 Focus Score를 제공하지만 눈 감음 감지는 공식 문서에 기재되어 있지 않습니다.",
                ),
                (
                    "ApolloOne과 Flipic Lens를 같이 써도 괜찮나요?",
                    "네. 메타데이터 편집·HDR·빠른 보정은 ApolloOne으로, 카탈로그 없는 빠른 1차 셀렉은 Flipic Lens로 나누어 쓸 수 있습니다.",
                ),
            ],
        },
        # 9. flowvision-alternative
        {
            "path": "/ko/guides/flowvision-alternative/",
            "short": "FlowVision vs Flipic Lens",
            "title": "FlowVision vs Flipic Lens: macOS 오픈소스 사진 뷰어 직접 비교 (2026)",
            "title_suffix": True,
            "desc": (
                "macOS용 FlowVision과 Flipic Lens 비교: 워터폴 그리드 탐색 vs 방향키 RAW 셀렉, 외장하드 캐시 속도, 동영상, macOS 버전 지원까지 한눈에 정리했습니다."
            ),
            "summary": "두 무료 오픈소스 네이티브 Swift Mac 사진 뷰어의 정면 비교",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p><strong>FlowVision</strong>과 <strong>Flipic Lens</strong>는 macOS에서 가장 주목받는 두 개의 무료 오픈소스 네이티브 Swift 사진 뷰어이지만, "
                "폴더를 바라보는 방식이 서로 다릅니다. FlowVision은 사진과 동영상을 워터폴·그리드 레이아웃으로 한눈에 펼쳐 보여 줍니다. "
                "반면 Flipic Lens는 한 번에 사진 한 장을 크게 열어 <kbd>←</kbd> <kbd>→</kbd> 방향키로 넘기고, 100% 초점을 확인하며, "
                "표준 XMP 별점으로 채택 컷을 고르는 데 최적화되어 있습니다. 서로를 복제하는 앱이 아니므로 그리드 탐색이 주인지, "
                "한 장씩 빠르게 셀렉하는지가 선택 기준이 됩니다.</p>\n"
                "<h2>FlowVision vs Flipic Lens 한눈에 비교</h2>\n"
                "<table><thead><tr><th>항목</th><th>FlowVision (macOS)</th><th>Flipic Lens (macOS)</th></tr></thead><tbody>\n"
                "<tr><td>가격</td><td>무료</td><td>무료 코어; 선택형 일회성 Pro</td></tr>\n"
                "<tr><td>라이선스</td><td>GPL-3.0</td><td>MIT</td></tr>\n"
                "<tr><td>최소 macOS</td><td>macOS 11.0 이상</td><td>macOS 12.0 이상 (Apple Silicon 및 Intel)</td></tr>\n"
                "<tr><td>기본 보기 방식</td><td>워터폴 &amp; 그리드 브라우저</td><td>단일 사진 뷰어 + 하단 필름스트립 (그리드는 Pro 워크벤치)</td></tr>\n"
                "<tr><td>카메라 RAW</td><td>지원</td><td>지원 (20종 이상 RAW + 페어 JPG/RAW 무손실 90° 회전)</td></tr>\n"
                "<tr><td>동영상 재생</td><td>같은 그리드 뷰에 기본 통합</td><td>폴더 순서 그대로 MP4/MOV/M4V 인라인 재생</td></tr>\n"
                "<tr><td>셀렉 &amp; XMP 별점</td><td>파일 관리, 태그 및 별점</td><td>1~5점 XMP 별점 &amp; 6~9 컬러 라벨 (Lightroom·Capture One 호환), 정리 모드</td></tr>\n"
                "<tr><td>초점 &amp; 노출 점검</td><td>기본 보기 및 확대</td><td>무료 <kbd>0</kbd> 키 100% 확대, <kbd>H</kbd> 히스토그램, <kbd>J</kbd> 클리핑, <kbd>K</kbd> 포커스 피킹, <kbd>A</kbd> AF 측거점</td></tr>\n"
                "<tr><td>외장하드 / SD 카드 캐시</td><td>일반 폴더 읽기</td><td>내장 500 MB Mac SSD 미리보기 캐시 + 순차 HDD 읽기</td></tr>\n"
                "<tr><td>가장 잘 맞는 용도</td><td>레퍼런스 라이브러리·사진/동영상 혼합 폴더 탐색</td><td>촬영 후 가져오기 없이 빠른 방향키 사진 셀렉</td></tr>\n"
                "</tbody></table>\n"
                "<h2>macOS용 FlowVision의 강점과 한계</h2>\n"
                "<p>FlowVision은 폴더 전체를 시각적으로 훑어볼 때 빛을 발합니다. 대표 기능인 워터폴 레이아웃은 가로·세로 비율이 뒤섞인 이미지를 "
                "어색한 잘림 없이 나란히 배치해 다운로드 폴더, 디자인 레퍼런스, 사진·동영상 혼합 아카이브를 훑기에 매우 쾌적합니다. "
                "탐색 중 파일 이동·복사·이름 변경·태그 지정과 폴더 간 이동도 바로 처리할 수 있습니다. "
                "네이티브 Swift로 작성되었고 GPL-3.0 라이선스이며 macOS 11.0 이상에서 동작합니다.</p>\n"
                "<p>반면 단일 프레임 사진 셀렉에서는 다소 무겁게 느껴질 수 있습니다. 촬영 직후 RAW 한 장을 더블클릭해 500장을 방향키로 빠르게 넘기며 "
                "눈 초점을 확인하고, 히스토그램·AF 포인트를 점검한 뒤 XMP 별점을 그대로 Lightroom이나 Capture One으로 넘기는 작업에는 "
                "셀렉 전용 뷰어가 훨씬 매끄럽습니다.</p>\n"
                "<h2>macOS용 Flipic Lens의 강점과 한계</h2>\n"
                '<p><a href="/ko/">Flipic Lens</a>는 정반대의 흐름에서 출발합니다. 사진 한 장이 창을 가득 채우고 아래에 자유 스크롤 필름스트립이 놓입니다. '
                "Finder에서 사진 아무거나 한 장을 더블클릭하면 <kbd>←</kbd> <kbd>→</kbd> 방향키로 폴더 전체를 넘길 수 있습니다. "
                "<kbd>0</kbd> 키를 누르고 있으면 포인터 위치가 즉시 100%로 확대되고, <kbd>H</kbd>/<kbd>J</kbd>/<kbd>K</kbd>/<kbd>A</kbd> 키로 "
                "실시간 RGB 히스토그램, 하이라이트 클리핑, 포커스 피킹, 카메라 AF 측거점을 확인하며, <kbd>1</kbd>~<kbd>5</kbd> 키로 "
                "표준 XMP 별점(RAW는 비파괴 <code>.xmp</code> 사이드카)을 기록합니다. 정리 모드는 연사·중복·눈 감음·흐림을 Mac에서 오프라인으로 묶어 주고, "
                f"500 MB 내장 SSD 캐시가 외장하드와 exFAT SD 카드를 가속합니다. MIT 라이선스(약 {SIZE}, macOS 12 이상)입니다.</p>\n"
                "<p>무료 버전에서 덜 강조되는 부분은 멀티 폴더 레퍼런스 탐색입니다. "
                "이미지·동영상 혼합 폴더를 워터폴 그리드로 훑거나 폴더 트리 기반 파일 관리를 주로 한다면 FlowVision이 그 그리드를 무료로 바로 제공합니다"
                "(Flipic Lens의 멀티 폴더 프로젝트 그리드는 선택형 Pro 워크벤치에 포함되어 있습니다).</p>\n"
                "<h2>FlowVision vs Flipic Lens, 무엇을 고를까?</h2>\n"
                "<ul>"
                "<li><strong>FlowVision 추천:</strong> 사진과 동영상이 섞인 폴더 전체를 무료 워터폴·그리드로 한눈에 훑고 싶거나 macOS 11/12 지원이 필요한 경우.</li>"
                "<li><strong>Flipic Lens 추천:</strong> 사진 한 장 더블클릭으로 윈도우식 방향키 탐색을 쓰고 싶거나, 외장하드 RAW 빠른 셀렉, Lightroom/Capture One용 XMP 별점, 무료 포커스 피킹·히스토그램·AF 측거점 오버레이가 필요한 경우.</li>"
                "<li><strong>둘 다 설치해 쓰기:</strong> 두 앱 모두 무료·경량·오픈소스 네이티브 macOS 앱이고 카탈로그 종속이 없으므로, 폴더 그리드 탐색은 FlowVision으로, 기본 더블클릭 사진 뷰어는 Flipic Lens로 병행하는 사용자도 많습니다.</li>"
                "</ul>\n"
                "<h2>FlowVision 참고 링크</h2>\n"
                '<p>FlowVision은 <a href="https://github.com/netdcy/FlowVision">github.com/netdcy/FlowVision</a>과 '
                '<a href="https://flowvision.app/">flowvision.app</a>에서 관리됩니다(GPL-3.0, macOS 11.0+, 카메라 RAW 및 동영상 지원). '
                '전체 Mac 라인업은 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a> 또는 '
                '<a href="/ko/guides/open-source-image-viewers-mac/">오픈소스 Mac 사진 뷰어 7선</a>에서 확인하세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "macOS에서 FlowVision과 Flipic Lens 중 어느 쪽이 더 좋나요?",
                    "사진과 동영상을 워터폴·그리드로 한꺼번에 훑거나 macOS 11/12를 쓴다면 FlowVision이 낫습니다. 사진 한 장을 더블클릭해 방향키로 넘기며 100% 초점·히스토그램·AF 측거점을 확인하고, 외장하드 RAW 셀렉과 Lightroom/Capture One XMP 별점 연동을 원한다면 Flipic Lens가 더 적합합니다.",
                ),
                (
                    "FlowVision과 Flipic Lens 모두 무료 오픈소스인가요?",
                    "네. FlowVision은 GPL-3.0 무료 오픈소스이며, Flipic Lens 역시 핵심 뷰어와 셀렉 도구 전체가 MIT 라이선스 무료 오픈소스입니다.",
                ),
                (
                    "두 앱 모두 macOS에서 카메라 RAW와 동영상을 지원하나요?",
                    "네. FlowVision은 폴더 브라우저 안에서 카메라 RAW와 동영상을 직접 지원합니다. Flipic Lens 역시 20종 이상의 카메라 RAW와 인라인 MP4/MOV 동영상 재생을 지원하며, 페어 JPG+RAW 무손실 90° 회전과 외장하드 SSD 캐시를 추가로 제공합니다.",
                ),
                (
                    "워터폴 그리드 대신 방향키 사진 셀렉용 FlowVision 대안이 있나요?",
                    "단일 사진 방향키 셀렉을 선호한다면 Flipic Lens가 가장 가까운 오픈소스 macOS 대안입니다. 사진 한 장 더블클릭 후 ← → 넘기기, 0 키 100% 확대, 1~5 표준 XMP 별점을 바로 쓸 수 있습니다.",
                ),
                (
                    "같은 사진 폴더에서 FlowVision과 Flipic Lens를 함께 써도 되나요?",
                    "네. 두 앱 모두 독자적인 데이터베이스로 사진을 가져오지 않고 기존 Finder 폴더를 그대로 읽습니다.",
                ),
            ],
        },
        # 10. read-iptc-caption-mac
        {
            "path": "/ko/guides/read-iptc-caption-mac/",
            "short": "Mac에서 IPTC 캡션 읽기",
            "title": "Mac에서 사진 IPTC 캡션(설명) 확인하고 오프라인 번역하는 방법",
            "title_suffix": True,
            "desc": (
                "사진의 캡션은 파일 메타데이터의 IPTC Description 필드에 저장됩니다. "
                "맥 미리보기 속성 보기에서 찾는 법과 Flipic Lens에서 I 키로 바로 읽고 macOS 오프라인 번역하는 방법을 안내합니다."
            ),
            "summary": "IPTC 캡션이 저장되는 위치와 Mac에서 확인·번역하는 법",
            "published": "2026-11-14",
            "updated": UPDATED,
            "body": (
                "<p>사진에 기록된 캡션은 이미지 파일 내부의 메타데이터 중 IPTC Photo Metadata Standard에서 Description이라 부르는 필드에 저장됩니다. "
                "Mac에서는 미리보기(Preview)의 속성 보기(Inspector)에서 찾아보거나, Flipic Lens에서 사진을 열고 <kbd>I</kbd> 키를 누르면 "
                "사진 정보 패널 최상단에서 캡션을 바로 확인할 수 있습니다.</p>\n"
                "<h2>캡션이 파일 내부에 저장되는 위치</h2>\n"
                '<p>IPTC 표준은 Description을 "캡션을 포함한 이미지의 텍스트 설명"으로 정의하며 필드 라벨을 Caption/Description으로 표기합니다. '
                "XMP에서는 <code>dc:description</code>으로, 구형 IIM 형식에서는 <code>2:120 Caption/Abstract</code>로 저장됩니다"
                '(<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#description">IPTC Photo Metadata Standard 2025.1, Description</a>).</p>\n'
                '<p>바로 옆의 Headline은 "캡션의 짧은 요약"으로 정의되는 별도 필드이며, 표준 문서에서도 Headline은 Title과 다르다고 명시합니다'
                '(<a href="https://iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html#headline">Headline</a>). '
                "두 필드 모두 IPTC 표준을 구성하는 두 스키마(IPTC Core 및 IPTC Extension) 중 IPTC Core에 속합니다"
                '(<a href="https://iptc.org/standards/photo-metadata/iptc-standard/">IPTC Photo Metadata Standard</a>).</p>\n'
                "<h2>맥 미리보기(Preview)에서 확인하기</h2>\n"
                '<p>Apple 미리보기 가이드는 속성 보기(Inspector) 창을 "파일 크기, 저작자 이름, 이미지 해상도 같은 정보를 보는 곳"으로 설명합니다. '
                "미리보기에서 사진을 열고 도구 막대의 정보(Info) 버튼을 누르세요. 속성 보기 안의 추가 정보(More Info) 탭은 "
                '"이미지의 다양한 포맷 정보와 촬영 위치를 확인"하는 곳이며, 키워드(Keywords) 탭에서는 이미지에 부여된 키워드를 볼 수 있습니다'
                '(<a href="https://support.apple.com/guide/preview/view-information-about-pdfs-and-images-prvw9c94f0a4/mac">미리보기에서 PDF 및 이미지 정보 보기</a>).</p>\n'
                "<p>Apple 공식 문서에 개별 메타데이터 필드 목록이 전부 나와 있지는 않으므로, 실제 파일에서는 추가 정보 탭 안의 세부 항목을 찾아 확인해야 합니다.</p>\n"
                "<h2>Flipic Lens에서 IPTC 캡션 바로 읽기</h2>\n"
                "<ol>"
                "<li>Flipic Lens에서 사진을 엽니다. 방향키로 같은 폴더의 다른 사진도 바로 넘겨 볼 수 있습니다.</li>"
                "<li><kbd>I</kbd> 키를 눌러 사진 정보 패널을 엽니다. 파일에 기록된 제목(IPTC Headline)과 캡션(IPTC Description)이 최상단에 나타나고, 아래로 작성자·크레딧·저작권·촬영 장소·키워드가 이어집니다.</li>"
                "<li><kbd>⇧I</kbd> 키를 누르거나 패널 오른쪽 위의 전환 버튼을 눌러 핵심(Essentials)과 전체(All) 보기를 전환합니다.</li>"
                "</ol>\n"
                "<p>전체 보기는 설명(Description), 크레딧 및 저작권(Credit &amp; Rights), 촬영(Capture), 이미지(Image), 위치(Location), 파일(File) "
                "6개 그룹으로 나뉘어 색상 모델, 방향, 해상도, 통신사 송고 참조 번호(transmission reference)까지 보여 줍니다. "
                "패널 안의 텍스트는 드래그해 복사할 수 있고 캡션 안의 링크도 바로 클릭할 수 있습니다. 이 기능은 모두 무료 버전에 포함되어 있습니다.</p>\n"
                "<h2>외국어 캡션 온디바이스 번역하기</h2>\n"
                "<p>캡션 언어가 앱 인터페이스 언어와 다르면 캡션 아래에 '번역' 버튼이 나타납니다. 번역을 누르면 원문은 그대로 둔 채 바로 아래에 번역문이 표시됩니다.</p>\n"
                "<p>Flipic Lens는 macOS에 내장된 번역을 사용하므로 모든 처리가 내 Mac에서만 실행되며 텍스트가 외부 서버로 전송되지 않습니다. "
                "특정 언어를 처음 번역할 때 macOS가 해당 언어 팩 다운로드를 요청하며, 캡션 번역 기능은 macOS 15 이상이 필요합니다.</p>\n"
                "<p>매번 클릭하지 않고 자동으로 번역하려면 <strong>설정 › 보기 › 사진 설명 자동 번역</strong>을 켜세요(기본값은 꺼짐).</p>\n"
                "<h2>읽기 전용 안내 (편집과의 차이)</h2>\n"
                '<p><a href="/ko/">Flipic Lens</a>는 IPTC 데이터를 읽기만 하며 캡션이나 기타 메타데이터를 직접 수정하지 않습니다. '
                "캡션을 새로 쓰거나 저작권 문구·키워드를 편집해야 한다면 메타데이터 편집기, 메타데이터 도구가 있는 에셋 브라우저, 또는 사진 송고 전용 앱을 사용하세요. "
                '어떤 앱이 메타데이터 편집을 지원하는지는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>에서 확인할 수 있습니다.</p>'
            ),
            "howto": [
                "Flipic Lens에서 사진을 엽니다.",
                "I 키를 눌러 사진 정보 패널을 열면 파일에 기록된 IPTC 제목과 캡션이 최상단에 표시됩니다.",
                "⇧I 키를 눌러 핵심 보기와 전체 보기를 전환합니다.",
                "캡션이 다른 언어로 되어 있으면 아래의 '번역' 버튼을 클릭합니다(macOS 15 이상).",
            ],
            "faq": [
                (
                    "사진 캡션은 파일의 어디에 저장되나요?",
                    "이미지 파일 메타데이터의 IPTC Description 필드(라벨: Caption/Description)에 저장됩니다. XMP에서는 dc:description, 구형 IIM 형식에서는 2:120 Caption/Abstract 항목에 기록됩니다.",
                ),
                (
                    "Mac에서 사진 설명(Description) 메타데이터를 보려면 어떻게 해야 하나요?",
                    "미리보기에서는 사진을 열고 도구 막대의 정보 버튼을 눌러 속성 보기의 추가 정보(More Info) 탭을 확인하세요. Flipic Lens에서는 I 키를 누르면 사진 정보 패널 맨 위에 캡션이 바로 표시됩니다.",
                ),
                (
                    "Flipic Lens에서 IPTC 캡션을 수정할 수도 있나요?",
                    "아니요. Flipic Lens는 IPTC 데이터를 읽기만 하며 수정하지 않습니다. 캡션을 편집하려면 IPTC 쓰기를 지원하는 메타데이터 편집 도구를 사용하세요.",
                ),
                (
                    "캡션을 번역할 때 내용이 외부 서버로 전송되나요?",
                    "아니요. macOS에 내장된 온디바이스 번역을 사용해 내 Mac에서만 처리됩니다. 처음 번역하는 언어는 macOS가 언어 팩 다운로드를 요청하며 macOS 15 이상이 필요합니다.",
                ),
                (
                    "IPTC 캡션 보기와 번역은 Pro 유료 기능인가요?",
                    "아니요. 사진 정보 패널, IPTC 캡션 표시, 온디바이스 캡션 번역 모두 무료 버전에 포함되어 있습니다.",
                ),
            ],
        },
        # 11. view-raw-files-mac
        {
            "path": "/ko/guides/view-raw-files-mac/",
            "short": "Mac에서 RAW 파일 보기",
            "title": "Mac에서 카메라 RAW 파일을 빠르게 보고 셀렉하는 방법",
            "title_suffix": True,
            "desc": (
                "Mac에서 ARW·CR3·NEF·RAF·DNG 카메라 RAW 폴더를 방향키로 빠르게 넘기고, "
                "0 키로 100% 등배 초점을 확인하며, 1~5 별점과 동명 RAW+JPG 페어까지 한 번에 처리하는 방법을 안내합니다."
            ),
            "summary": "카탈로그 없이 RAW 폴더를 열어 방향키로 넘기고 100% 초점 확인하기",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                "<p>카메라 메모리 카드의 RAW 파일을 Mac 폴더에 복사한 뒤 Flipic Lens로 폴더를 열고 아무 사진이나 더블클릭하면 "
                "<kbd>←</kbd> <kbd>→</kbd> 방향키로 바로 넘겨 볼 수 있습니다. 가져오기 과정도 카탈로그도 필요 없습니다. "
                "Flipic Lens는 ARW, CR2, CR3, NEF, RAF, DNG 등 주요 카메라 RAW 포맷을 바로 엽니다.</p>\n"
                "<h2>훑어보기(Quick Look) vs 폴더형 뷰어</h2>\n"
                "<p>몇 장만 잠깐 확인할 때는 훑어보기(Quick Look)도 편리합니다. Finder에서 파일을 선택하고 <kbd>Space</kbd>를 누른 뒤 방향키로 넘기면 됩니다. "
                "이미 어느 파일을 볼지 알 때는 유용하지만, 폴더 전체가 아니라 선택한 항목 안에서만 이동한다는 한계가 있습니다.</p>\n"
                "<p>또한 훑어보기는 창을 닫으면 선택 상태가 그대로 사라집니다. 반면 폴더형 뷰어는 폴더를 열어 둔 상태를 유지하므로 잠시 쉬었다가 보던 자리에서 이어서 확인할 수 있습니다.</p>\n"
                "<p>첫 사진부터 끝까지 차근차근 넘기려면 폴더형 뷰어가 훨씬 편합니다. Flipic Lens는 폴더를 있는 그대로 읽으므로 "
                "다음 사진이 우연히 선택한 파일이 아니라 폴더 안의 실제 다음 파일이 됩니다"
                '(미리보기와 훑어보기 방식은 <a href="/ko/guides/mac-preview-next-image/">맥 미리보기 다음 사진 넘기는 방법</a> 참고). '
                "이름, 촬영 날짜, 수정 날짜, 파일 크기 순으로 정렬도 바로 바꿀 수 있습니다.</p>\n"
                "<h2>별점 매기기 전에 100% 등배 초점 확인하기</h2>\n"
                "<p>인물의 눈이나 디테일에 마우스 포인터를 올리고 <kbd>0</kbd> 키를 누르고 있으면 그 위치가 즉시 100%로 확대됩니다. "
                "키에서 손을 떼면 다시 창 맞춤으로 돌아옵니다. <kbd>I</kbd> 키를 누르면 카메라, 렌즈, 셔터 속도, 조리개, ISO, 촬영 날짜를 볼 수 있습니다. "
                "두 컷이 비슷해 보일 때는 <kbd>C</kbd> 키로 2장, <kbd>⇧C</kbd> 키로 4장을 나란히 비교하세요.</p>\n"
                "<p>연사 촬영에서는 두 컷을 앞뒤로 오가며 기억에 의존해 비교하는 것보다 나란히 띄워 두는 편이 훨씬 정확합니다. "
                "비교 뷰는 확대 배율과 위치를 자동으로 동기화해 주므로 눈 초점과 표정 차이를 한눈에 가려낼 수 있습니다.</p>\n"
                "<p>확인이 끝나면 <kbd>1</kbd>~<kbd>5</kbd> 키로 별점을 주고 <kbd>P</kbd> 키로 채택 표시를 남깁니다. "
                "별점은 표준 XMP로 기록되며 JPEG·HEIC·TIFF에는 파일 내부에, 제조사 RAW에는 같은 이름의 <code>.xmp</code> 사이드카에 저장되므로 원본 RAW 파일은 전혀 변경되지 않습니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="포인터 위치를 100% 확대해 초점을 확인하는 Flipic Lens 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>0 키를 누르고 있으면 포인터 위치가 100%로 확대되고, 손을 떼면 창 맞춤으로 돌아옵니다.</figcaption></figure>\n"
                "<h2>간단한 RAW 셀렉 루틴</h2>\n"
                "<ol>"
                "<li>메모리 카드를 폴더에 복사합니다. 아직 파일 이름을 바꾸지 마세요.</li>"
                '<li><a href="/ko/">Flipic Lens</a>에서 폴더를 열고 첫 장부터 방향키로 넘기며 초점이 애매한 컷에서 <kbd>0</kbd> 키를 눌러 확인합니다.</li>'
                "<li>살릴 컷은 <kbd>1</kbd>~<kbd>5</kbd> 별점, 보정할 컷은 <kbd>P</kbd> 채택 표시를 남긴 뒤 탈락 컷을 정리합니다.</li>"
                "</ol>\n"
                "<h2>같은 이름의 RAW+JPG 동시 촬영 처리</h2>\n"
                "<p>카메라에서 RAW와 JPG를 함께 저장한 경우 무료 버전에서는 두 장으로 표시되지만 별점·삭제·이동·내보내기 시 한 쌍으로 함께 처리되며, "
                "정리 모드에서도 하나로 계산합니다. Pro 버전에서는 'JPG와 RAW 합쳐 보기'로 두 파일을 한 장처럼 묶어 보고 <kbd>V</kbd> 키로 RAW와 JPG를 즉시 전환할 수 있습니다.</p>\n"
                '<p>연사 비교 요령은 <a href="/ko/guides/compare-photos-side-by-side-mac/">Mac에서 비슷한 사진 나란히 비교하기</a>를 참고하세요. '
                "Flipic Lens를 기본 뷰어로 지정하려면 설정(<kbd>⌘,</kbd>)에서 '기본 뷰어로 설정'을 클릭하면 일반 이미지와 카메라 RAW가 한꺼번에 연결됩니다.</p>\n"
                '<p>다른 무료 뷰어도 함께 살펴보려면 <a href="/ko/guides/open-source-image-viewers-mac/">오픈소스 Mac 사진 뷰어 7선</a>을, '
                '촬영 전체를 정리하는 흐름은 <a href="/ko/guides/cull-photos-on-mac/">Mac 행사 사진 셀렉 가이드</a>를 확인하세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "Flipic Lens로 RAW 파일을 열거나 별점을 매기면 원본 RAW가 수정되나요?",
                    "아니요. 열람은 읽기 전용이며, 제조사 RAW에 부여한 별점은 같은 이름의 .xmp 사이드카 파일에 저장되므로 원본 RAW 파일은 전혀 건드리지 않습니다.",
                ),
                (
                    "같은 이름의 RAW와 JPG를 한 장으로 묶어 볼 수 있나요?",
                    "무료 버전에서는 두 장으로 표시되지만 별점·삭제·이동·내보내기 시 한 쌍으로 함께 동작합니다. Pro 버전에서는 두 파일을 한 장으로 합쳐 보고 V 키로 RAW와 JPG를 전환할 수 있습니다.",
                ),
                (
                    "Flipic Lens는 어떤 카메라 RAW 포맷을 지원하나요?",
                    "ARW, CR2, CR3, NEF, RAF, DNG 등 주요 카메라 RAW를 지원하며, 그 밖에 macOS가 디코딩할 수 있는 RAW 포맷도 대부분 열 수 있습니다.",
                ),
            ],
        },
        # 12. irfanview-for-mac
        {
            "path": "/ko/guides/irfanview-for-mac/",
            "short": "맥 꿀뷰 · IrfanView 대안",
            "title": "맥 꿀뷰(Honeyview) · IrfanView 무료 대안 3종",
            "title_suffix": False,
            "desc": (
                "꿀뷰(Honeyview)와 IrfanView는 Windows 전용입니다. "
                "방향키 넘기기와 휠 확대를 지원하는 맥 무료 대안 3종(Flipic Lens, XnView MP, qView) 비교."
            ),
            "summary": "맥용 공식 버전은 없습니다 — 꿀뷰·윈도우 사진 뷰어 조작감별 네이티브 대안 선택법",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>IrfanView, 반디소프트 꿀뷰(Honeyview), 그리고 윈도우 기본 사진 뷰어는 모두 똑같은 방식으로 움직입니다. "
                "사진 한 장을 열면 방향키로 폴더의 다음 사진을 넘기고, 마우스 휠로 바로 확대합니다. "
                "하지만 맥(macOS) 기본 미리보기(Preview)는 이렇게 동작하지 않기 때문에, 윈도우에서 맥으로 넘어온 사용자가 가장 먼저 찾아 헤매는 것이 바로 "
                "'맥 꿀뷰', '맥 IrfanView', '윈도우 사진 뷰어 같은 맥 앱'입니다.</p>\n"
                "<h2>맥(Mac)용 공식 IrfanView나 꿀뷰가 있나요?</h2>\n"
                "<p>아니요. IrfanView는 공식적으로 Windows만 지원하며, 한국에서 많이 쓰는 반디소프트 꿀뷰(Honeyview) 역시 Windows 전용입니다. "
                '인터넷에 "IrfanView for Mac"이나 "맥용 꿀뷰"라는 이름으로 올라온 파일은 전혀 다른 앱이거나 Windows 프로그램을 Wine으로 감싼 형태이므로 '
                "비공식 설치 파일은 주의해야 합니다.</p>\n"
                "<h2>Mac에서 네이티브로 돌아가는 무료 대안 3종</h2>\n"
                f'<p><strong><a href="/ko/">Flipic Lens</a></strong>: 무료 오픈소스(MIT), 약 {SIZE}의 가벼운 Mac 네이티브 뷰어입니다. '
                "꿀뷰나 윈도우 사진 뷰어처럼 사진 한 장을 더블클릭해 <kbd>←</kbd> <kbd>→</kbd> 방향키로 폴더 전체를 넘길 수 있으며, "
                "기본 설정으로 마우스 휠 확대와 <kbd>0</kbd> 키 포인터 위치 100% 등배 확대를 지원합니다. "
                "모든 단축키를 원하는 대로 바꿀 수 있고, Mos 같은 유틸리티로 마우스 스크롤 방향을 뒤집어 둔 경우 확대 방향도 반전할 수 있습니다.</p>\n"
                "<p><strong>XnView MP</strong>: 개인 용도 무료인 크로스 플랫폼 뷰어 겸 파일 관리자입니다. "
                "대량 포맷 변환과 메타데이터 작업에 매우 강하지만, 가벼운 사진 감상용으로는 화면 구성이 다소 복잡할 수 있습니다.</p>\n"
                "<p><strong>qView</strong>: 불필요한 UI 없이 이미지 자체만 띄워 주는 초미니멀 오픈소스 뷰어입니다. "
                "의도적으로 기능을 최소화해 아주 단순한 넘기기만 필요한 분에게 맞습니다.</p>\n"
                "<h2>윈도우에서 맥으로 넘어왔을 때 달라지는 점</h2>\n"
                "<ul>"
                "<li><strong>기본 뷰어 지정:</strong> Flipic Lens의 설정(<kbd>⌘,</kbd>) › 일반에서 '기본 뷰어로 설정'을 한 번만 누르면 JPEG·PNG·HEIC·WebP·RAW가 모두 연결됩니다.</li>"
                "<li><strong>사진 삭제 단축키:</strong> macOS에서는 Delete 키 단독으로는 지워지지 않고 <kbd>⌘⌫</kbd>(Command + Delete)를 눌러야 휴지통으로 이동합니다.</li>"
                "<li><strong>마우스 휠 스크롤 방향:</strong> macOS는 윈도우와 반대인 '자연스러운 스크롤'이 기본입니다. 시스템 설정에서 바꾸거나, 트랙패드는 그대로 두고 마우스만 뒤집으려면 Mos 같은 앱을 많이 함께 씁니다.</li>"
                "</ul>\n"
                '<p>맥 기본 미리보기 자체에서 다음 사진을 넘기는 단축키나 훑어보기 활용법은 <a href="/ko/guides/mac-preview-next-image/">맥 미리보기에서 다음 사진 넘기는 3가지 방법</a>을, '
                '전체 뷰어 기능 비교는 <a href="/ko/compare/">Mac 사진 뷰어 및 셀렉 프로그램 비교</a>를 참고하세요.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}zoom.webp" alt="포인터 위치를 100% 확대해 확인하는 Flipic Lens 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>0 키를 누르고 있으면 포인터 위치가 100%로 확대되고, 손을 떼면 창 맞춤으로 돌아옵니다.</figcaption></figure>"
            ),
            "howto": [],
            "faq": [
                (
                    "맥(macOS)용 공식 꿀뷰(Honeyview)나 IrfanView 버전이 있나요?",
                    "아니요. 반디소프트 꿀뷰와 IrfanView 모두 Windows 전용입니다. 'Mac 버전'으로 올라온 비공식 패키지는 다른 앱이거나 Wine 래퍼인 경우가 많으므로 Mac 네이티브 앱을 사용하는 것이 안전합니다.",
                ),
                (
                    "꿀뷰나 윈도우 사진 뷰어처럼 더블클릭 후 방향키·마우스 휠로 보는 무료 맥 앱은 무엇인가요?",
                    "Flipic Lens가 가장 비슷한 사용감을 제공합니다. 사진 한 장만 더블클릭해도 ← → 방향키로 폴더 전체를 넘기고, 마우스 휠 확대와 0 키 100% 등배 초점 확인, 단축키 커스터마이징을 모두 무료로 쓸 수 있습니다.",
                ),
                (
                    "맥에서 사진을 지울 때 Delete 키가 안 먹는 이유는 무엇인가요?",
                    "macOS는 Windows와 달리 단독 Delete 키로 파일을 삭제하지 않고 ⌘⌫(Command + Delete)로 휴지통에 보냅니다. Flipic Lens에서도 ⌘⌫로 삭제하고 ⌘Z로 즉시 되돌릴 수 있습니다.",
                ),
            ],
        },
        # 13. batch-convert-heic-to-jpg-mac
        {
            "path": "/ko/guides/batch-convert-heic-to-jpg-mac/",
            "short": "HEIC → JPG 일괄 변환",
            "title": "Mac에서 아이폰 HEIC 사진을 JPG로 무료 일괄 변환하는 4가지 방법",
            "title_suffix": True,
            "desc": (
                "Mac에서 아이폰 HEIC 사진을 JPG로 한꺼번에 변환하는 4가지 무료 방법: "
                "Finder 이미지 변환 빠른 동작, 미리보기 내보내기, 터미널 sips 명령어, 그리고 폴더 전체를 한 번에 변환하는 Flipic Lens."
            ),
            "summary": "Finder 빠른 동작, 미리보기, sips 명령어, 또는 폴더 전체 일괄 변환",
            "published": "2026-12-13",
            "updated": UPDATED,
            "body": (
                "<p>아이폰은 용량을 아끼기 위해 사진을 HEIC 형식으로 저장하지만, Windows PC나 관공서·웹 업로드 양식, 구형 프로그램에서는 "
                "HEIC를 열지 못하는 경우가 많습니다. Mac에서는 유료 프로그램 없이도 무료로 JPG 변환이 가능하며, "
                "한 번에 몇 장을 바꾸는지와 클릭 수에 따라 아래 4가지 중 편한 방법을 고르면 됩니다.</p>\n"
                "<h2>1. Finder 빠른 동작: 이미지 변환</h2>\n"
                "<ol>"
                "<li>Finder에서 변환할 HEIC 파일들을 선택합니다.</li>"
                "<li>우클릭(Control-클릭)한 뒤 <strong>빠른 동작 › 이미지 변환</strong>을 선택합니다.</li>"
                "<li>포맷을 JPEG, 이미지 크기를 '실제 크기'로 맞추고 <strong>JPEG(으)로 변환</strong>을 클릭합니다.</li>"
                "</ol>\n"
                "<p>변환된 JPG 파일이 원본 옆에 생성됩니다. macOS 12부터 기본 내장되어 있어 수십 장 정도를 급히 바꿀 때 간편합니다.</p>\n"
                "<h2>2. 미리보기(Preview)에서 일괄 내보내기</h2>\n"
                "<p>변환할 사진들을 미리보기 한 창에 함께 연 뒤, 사이드바에서 모든 썸네일을 선택(<kbd>⌘A</kbd>)하고 "
                "<strong>파일 › 선택한 이미지 내보내기…</strong>를 눌러 옵션에서 포맷을 JPEG로 지정합니다.</p>\n"
                "<h2>3. 터미널의 sips 명령어 사용</h2>\n"
                '<pre><code>mkdir -p jpg && for f in *.HEIC *.heic; do [ -e "$f" ] && sips -s format jpeg "$f" --out "jpg/${f%.*}.jpg"; done</code></pre>\n'
                "<p>사진이 있는 폴더 안에서 실행하면 결과물이 <code>jpg</code> 하위 폴더에 저장되며, 수천 장도 무리 없이 처리합니다.</p>\n"
                '<h2>4. <a href="/ko/">Flipic Lens</a>: 폴더 전체 한 번에 변환</h2>\n'
                "<ol>"
                "<li>Flipic Lens에서 사진 폴더를 엽니다.</li>"
                "<li>메뉴에서 <strong>도구 › 형식 일괄 변환…</strong>을 선택하거나 <kbd>⇧⌘C</kbd>를 누릅니다.</li>"
                "<li>포맷을 JPEG로 고르고 품질을 설정한 뒤 변환을 시작합니다.</li>"
                "</ol>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="JPEG, PNG, HEIC 일괄 변환 옵션을 보여 주는 Flipic Lens 대화 상자" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>변환된 파일은 하위 폴더에 저장되며 원본 파일은 그대로 보존됩니다.</figcaption></figure>"
            ),
            "howto": [
                "Flipic Lens에서 HEIC 사진이 들어 있는 폴더를 엽니다.",
                "도구 › 형식 일괄 변환…(⇧⌘C)을 선택합니다.",
                "출력 형식을 JPEG로 선택하고 품질을 설정한 뒤 변환을 시작합니다.",
            ],
            "faq": [
                (
                    "HEIC를 JPG로 일괄 변환하면 원본 HEIC 파일이 삭제되나요?",
                    "아니요. Finder 이미지 변환, 미리보기 내보내기, 터미널 sips 명령어, Flipic Lens 모두 원본 HEIC 파일을 건드리지 않고 새 JPG 파일을 생성합니다. Flipic Lens는 변환 결과를 별도 하위 폴더에 저장합니다.",
                ),
                (
                    "수백~수천 장의 HEIC 파일을 JPG로 바꿀 때는 어떤 방법이 가장 좋나요?",
                    "수십 장 이하는 Finder 빠른 동작이 간편하지만, 수백~수천 장을 품질까지 조절하며 안정적으로 변환하려면 Flipic Lens의 형식 일괄 변환(⇧⌘C)이나 터미널 sips 명령어가 빠릅니다.",
                ),
                (
                    "Flipic Lens의 HEIC → JPG 일괄 변환은 무료 기능인가요?",
                    "네. 폴더 전체를 JPEG, PNG, HEIC로 일괄 변환하는 기능은 무료 오픈소스 버전에 포함되어 있으며 실시간 진행률 확인과 중간 취소도 지원합니다.",
                ),
            ],
        },
        # 14. check-focus-histogram-zebra-mac
        {
            "path": "/ko/guides/check-focus-histogram-zebra-mac/",
            "short": "히스토그램 · 피킹 · AF 측거점",
            "title": "Mac에서 포커스 피킹, 카메라 AF 측거점, 히스토그램 & 클리핑 무료 점검하기",
            "title_suffix": True,
            "desc": (
                "Lightroom으로 가져오기 전에 Mac 폴더 뷰어에서 실시간 RGB 히스토그램(H), 하이라이트·암부 클리핑 제브라(J), "
                "포커스 피킹(K), 카메라 AF 측거점(A)을 모두 무료로 확인하는 방법을 안내합니다."
            ),
            "summary": "Lightroom 가져오기 전 H/J/K/A 단축키로 노출과 초점 점검하기",
            "published": "2026-11-23",
            "updated": UPDATED,
            "body": (
                "<p>작은 썸네일만 보고 셀렉하면 미세하게 핀이 어긋난 컷이나 복구 불가능한 하이라이트 날림 컷까지 보정 카탈로그로 그대로 들어가게 됩니다. "
                "그렇다고 노출과 초점만 확인하려고 모든 사진을 Lightroom으로 가져오는 것도 시간 낭비입니다. "
                '<a href="/ko/">Flipic Lens</a>에서는 폴더 뷰어 안에서 <kbd>H</kbd>, <kbd>J</kbd>, <kbd>K</kbd>, <kbd>A</kbd> 키를 눌러 '
                "기술 점검을 바로 끝낼 수 있으며, 네 가지 오버레이 모두 무료입니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}inspect-suite-en.webp" alt="실시간 RGB 히스토그램, 빨간 하이라이트 제브라, 시안 포커스 피킹, 초록색 카메라 AF 측거점을 함께 표시한 Flipic Lens 단일 뷰어 점검 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>실시간 RGB 히스토그램(H), 하이라이트 클리핑 제브라(J), 시안 포커스 피킹(K), 카메라 AF 측거점(A)을 사진 폴더에서 바로 실행한 화면.</figcaption></figure>\n"
                "<h2>단축키 한 번으로 켜는 4가지 기술 점검 오버레이</h2>\n"
                "<table><thead><tr><th>단축키</th><th>오버레이</th><th>사진 셀렉에서의 활용</th></tr></thead><tbody>\n"
                "<tr><td><kbd>H</kbd></td><td>실시간 RGB 및 휘도 히스토그램</td><td>RGB·휘도 곡선과 정확한 암부(<code>S %</code>)·하이라이트(<code>H %</code>) 클리핑 비율을 표시해 화면 밝기에 속지 않고 노출을 점검할 수 있습니다.</td></tr>\n"
                "<tr><td><kbd>J</kbd></td><td>하이라이트 및 암부 클리핑 제브라</td><td>날아간 하이라이트는 빨간 사선, 묻힌 암부는 파란 사선으로 칠해 웨딩드레스·하늘·설원 디테일 손실을 즉시 알아차립니다.</td></tr>\n"
                "<tr><td><kbd>K</kbd></td><td>포커스 피킹 (초점 피킹)</td><td>가장 선명한 고대비 경계를 시안(청록) 색으로 강조해 연사 중 초점이 눈·귀·배경 어디에 맞았는지 한눈에 판별합니다.</td></tr>\n"
                "<tr><td><kbd>A</kbd></td><td>카메라 AF 측거점(AF 포인트) 표시</td><td>촬영 당시 카메라가 기록한 자동 초점 박스를 겹쳐 보여 주어 AF 오차인지 셔터 흔들림인지 구분할 수 있습니다.</td></tr>\n"
                "</tbody></table>\n"
                "<h2>지원하는 카메라 AF 측거점 메타데이터</h2>\n"
                "<p>Flipic Lens는 표준 메타데이터와 카메라 제조사별 AF 정보를 모두 읽어 들이며, 사진을 90° 회전해도 모든 오버레이 위치가 정확하게 정렬됩니다.</p>\n"
                "<ul>\n"
                "<li>표준 EXIF <code>SubjectArea</code></li>\n"
                "<li>XMP <code>mwg-rs:Regions</code></li>\n"
                "<li>Sony MakerNotes (<code>0x2027</code> 초점 위치)</li>\n"
                "<li>Fujifilm MakerNotes (<code>0x1023</code> 초점 픽셀 좌표)</li>\n"
                "</ul>\n"
                "<h2>100% 등배 초점 확인 및 다중 비교와 함께 쓰기</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>0</kbd> 키 누르고 있기:</strong> 초록색 AF 측거점이나 인물의 눈 위에 포인터를 대고 <kbd>0</kbd> 키를 누르고 있으면 그 위치가 100%로 확대되며, 손을 떼면 창 맞춤으로 돌아옵니다.</li>\n"
                '<li><strong><kbd>C</kbd> / <kbd>⇧C</kbd> 나란히 비교:</strong> 2장 또는 4장을 확대·이동 동기화 상태로 대조합니다. 연사가 더 많다면 <a href="/ko/pro/">Pro 워크벤치</a>에서 최대 9장까지 동시 비교하며 활성 사진에 맞춰 실시간 사진 정보 카드와 RGB 히스토그램이 따라옵니다.</li>\n'
                "<li><strong>빠른 정렬(<kbd>⇅</kbd>) &amp; 필름스트립 휠 탐색:</strong> 오른쪽 상단 바에서 정렬 기준을 즉시 바꾸고 하단 필름스트립 위에서 마우스 휠로 부드럽게 넘길 수 있습니다.</li>\n"
                "</ul>\n"
                '<p><a href="/ko/guides/view-raw-files-mac/">Mac에서 RAW 파일 빠르게 보는 방법</a>과 '
                '<a href="/ko/guides/compare-photos-side-by-side-mac/">비슷한 사진 나란히 비교하기</a>도 함께 참고해 보세요.</p>'
            ),
            "howto": [
                "촬영 폴더에서 RAW 또는 JPEG 파일을 더블클릭해 Flipic Lens로 엽니다.",
                "H 키로 실시간 RGB·휘도 히스토그램, J 키로 빨강/파랑 하이라이트·암부 클리핑 제브라를 확인합니다.",
                "K 키로 시안 포커스 피킹, A 키로 카메라가 기록한 AF 측거점 박스를 겹쳐 확인합니다.",
                "피사체에 포인터를 올리고 0 키를 눌러 100% 선명도를 최종 확인한 뒤 1~5 키로 별점을 매깁니다(Lightroom 호환 XMP 기록).",
            ],
            "faq": [
                (
                    "히스토그램, 포커스 피킹, 클리핑 경고, 카메라 AF 측거점은 모두 무료인가요?",
                    "네. 단일 뷰어의 네 가지 오버레이(H, J, K, A)는 모두 완전 무료이며 오픈소스 코어에 포함되어 있습니다.",
                ),
                (
                    "카메라 RAW 파일에서도 네 가지 점검 기능이 작동하나요?",
                    "네. 히스토그램·제브라·포커스 피킹은 현재 표시된 이미지를 기준으로 실시간 계산되며, AF 측거점은 원본을 건드리지 않고 RAW 헤더의 EXIF 및 Sony·Fujifilm MakerNotes에서 직접 읽어 옵니다.",
                ),
                (
                    "일부 사진에서 A 키를 눌러도 AF 박스가 안 나오는 이유는 무엇인가요?",
                    "수동 초점(MF)으로 찍은 사진, AF 좌표를 기록하지 않는 일부 카메라 모델, 또는 내보내기 과정에서 MakerNotes가 제거된 파일에는 AF 좌표가 없습니다. Flipic Lens는 임의로 추측해 그리지 않으므로 이 경우 포커스 피킹(K)과 0 키 100% 확대를 함께 활용하세요.",
                ),
                (
                    "이 오버레이들을 켜 두면 방향키 고속 넘기기가 느려지나요?",
                    "아니요. 오버레이 연산은 메인 스레드 밖에서 비동기로 실행되며 다음 사진으로 계속 넘기면 지나간 프레임의 연산을 즉시 취소합니다.",
                ),
            ],
        },
        # 15. compare-photos-side-by-side-mac
        {
            "path": "/ko/guides/compare-photos-side-by-side-mac/",
            "short": "사진 나란히 비교하기",
            "title": "Mac에서 비슷한 사진 2장·4장 나란히 비교하는 방법 (확대 동기화)",
            "title_suffix": True,
            "desc": (
                "Mac에서 비슷한 연사 2장이나 4장을 확대·이동 동기화로 나란히 띄워 초점과 표정을 정확히 대조하고 채택 컷을 고르는 방법을 안내합니다."
            ),
            "summary": "2장 또는 4장을 확대·이동 동기화로 나란히 놓고 초점·표정 고르기",
            "published": "2026-11-07",
            "updated": UPDATED,
            "body": (
                f'<img class="shot" src="{SHOTS}compare-focus-en.webp" alt="같은 백조의 연사 2장을 같은 위치로 확대해 나란히 비교하는 Flipic Lens 화면: 왼쪽은 선명하고 오른쪽은 초점이 맞지 않음" width="1600" height="1075" fetchpriority="high">\n'
                '<p>Mac에서 비슷한 사진을 나란히 비교하려면 <a href="/ko/">Flipic Lens</a>에서 <kbd>C</kbd> 키를 누르세요. '
                "두 컷이 같은 배율로 나란히 열려 위 오른쪽 사진처럼 초점이 살짝 나간 컷이 한눈에 드러납니다.</p>\n"
                "<p>Flipic Lens에서 폴더를 열고 비교를 시작할 첫 번째 사진을 찾은 뒤 <kbd>C</kbd>를 누르면 2장이 나란히 배치됩니다. "
                "<kbd>⇧C</kbd>를 누르면 4장을 한꺼번에 비교합니다. 확대와 드래그 이동이 기본적으로 모든 분할 창에 동기화되므로 "
                "각 사진의 정확히 같은 부위를 동시에 들여다볼 수 있습니다.</p>\n"
                "<h2>2장 비교 vs 4장 비교, 언제 쓸까?</h2>\n"
                "<p>2장 비교는 연사의 마지막 후보 2장 중에서 결정할 때 좋습니다. 한쪽은 눈 초점이 더 선명하고 다른 쪽은 표정이 더 좋은 상황을 깔끔하게 가려냅니다. "
                "4장 비교는 초반 단계에서 짧은 연사 묶음 전체를 한눈에 펼쳐 놓고 후보를 좁혀 나갈 때 유용합니다.</p>\n"
                "<p>좋은 습관은 별점을 매기기 전에 먼저 비교하는 것입니다. 옆 컷을 보지 않은 채 먼저 별점을 주면 실제로 더 좋은 사진이 아니라 "
                "습관적으로 처음 본 컷을 남기게 되기 쉽습니다.</p>\n"
                "<p>비교 뷰는 편집이 아니라 판별을 위한 화면입니다. 파일을 합치거나 사본을 만들지 않고 폴더 안의 원본을 그대로 보며, "
                "비교 창 안에서 바로 별점을 주거나 탈락 컷을 삭제할 수 있습니다.</p>\n"
                "<h2>여러 컷의 초점을 동시에 확인하는 요령</h2>\n"
                "<p><kbd>0</kbd> 키를 누르면 포인터 위치가 100%로 확대됩니다. 창들이 동기화되어 있으므로 화면을 이동해도 모든 컷에서 같은 영역이 유지됩니다. "
                "구도가 살짝 달라 한쪽 창만 미세하게 움직이고 싶다면 <kbd>⌥</kbd> 키를 누른 채 해당 창을 드래그하세요. "
                "<kbd>⇧L</kbd>을 누르면 동기화를 끌 수 있고 다시 누르면 켜집니다.</p>\n"
                "<p><kbd>←</kbd> <kbd>→</kbd> 방향키로 폴더를 이동하며 다음 쌍이나 묶음을 불러옵니다. 채택할 컷이 결정되면 <kbd>1</kbd>~<kbd>5</kbd>로 별점을 주거나 "
                "<kbd>P</kbd>로 채택 표시를 남기고, 탈락 컷은 <kbd>⌘⌫</kbd>로 휴지통에 보냅니다.</p>\n"
                "<h2>간단한 나란히 비교 루틴</h2>\n"
                "<ol>"
                "<li>폴더를 열고 짧은 연사 묶음의 첫 프레임을 찾습니다.</li>"
                "<li>2장은 <kbd>C</kbd>, 4장은 <kbd>⇧C</kbd>를 누른 뒤 <kbd>0</kbd> 키로 인물의 눈 초점을 확인합니다.</li>"
                "<li>채택 컷에 별점을 매기고 <kbd>→</kbd> 키로 다음 묶음으로 넘어가 반복합니다.</li>"
                "</ol>\n"
                "<h2>나란히 비교가 가장 빛나는 순간</h2>\n"
                "<p>눈 깜빡임, 고개의 미세한 각도 차이, 초점이 눈이 아니라 귀에 맞은 연사 컷을 가려낼 때 가장 효과적입니다. "
                "한 장씩 앞뒤로 넘기면 방금 본 디테일이 기억에서 흐려지지만, 같은 배율로 두 창을 나란히 두면 차이가 즉시 보입니다.</p>\n"
                "<p>단체 사진 연사에서 모두가 눈을 뜨고 정면을 본 컷을 고를 때도 큰 도움이 됩니다. "
                "대부분의 짧은 연사는 4분할로 충분하며, 아주 긴 연사는 먼저 방향키로 훑으며 별점으로 추린 뒤 비교하는 편이 빠릅니다.</p>\n"
                "<p>나란히 비교 기능은 사진 열람, 별점, 채택 표시, 필터링, 내보내기, 정리 모드와 마찬가지로 무료입니다. "
                '전체 행사 셀렉 흐름은 <a href="/ko/guides/cull-photos-on-mac/">Mac에서 수백 장의 행사 사진 셀렉하기</a>에서, '
                'RAW 워크플로는 <a href="/ko/guides/view-raw-files-mac/">Mac에서 RAW 파일 빠르게 보는 방법</a>에서, '
                '다른 무료 뷰어 목록은 <a href="/ko/guides/open-source-image-viewers-mac/">오픈소스 Mac 사진 뷰어 7선</a>에서 확인하세요.</p>'
            ),
            "howto": [],
            "faq": [
                (
                    "사진 나란히 비교 기능은 무료인가요?",
                    "네. 2장·4장 나란히 비교는 열람, 별점, 채택 표시, 필터링, 내보내기, 정리 모드와 함께 모두 무료입니다.",
                ),
                (
                    "2장보다 많은 사진도 한 번에 비교할 수 있나요?",
                    "무료 뷰어에서 C 키로 2장, ⇧C 키로 4장을 비교할 수 있습니다.",
                ),
                (
                    "창 하나만 따로 움직였거나 동기화를 끄고 싶을 때는 어떻게 하나요?",
                    "Option(⌥) 키를 누른 채 드래그하면 해당 창만 단독으로 미세 조정할 수 있으며, ⇧L 키로 확대·이동 동기화를 끄고 켤 수 있습니다.",
                ),
            ],
        },
        # 16. mac-photo-collage-maker-grid-freeform
        {
            "path": "/ko/guides/mac-photo-collage-maker-grid-freeform/",
            "short": "Mac 콜라주 · 자유 캔버스",
            "title": "Mac 사진 합치기·콜라주: 격자·긴 사진·자유 캔버스",
            "title_suffix": False,
            "desc": (
                "Mac Flipic Lens 콜라주 스튜디오로 무료 격자·긴 사진과 Pro 자유 캔버스(부분 2×2 격자, ⌘G 그룹화, 자동 저장)를 만들어 보세요."
            ),
            "summary": "무료 격자·긴 스트립과 Pro 자유 캔버스(부분 2×2/3×3 격자 · ⌘G 그룹화 · 자동 초안 저장)",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>대부분의 일반 콜라주 앱은 원본 사진을 꽉 막힌 틀에 억지로 끼워 맞추거나 40MB 카메라 파일을 웹용 저화질로 압축해 버립니다. "
                "반대로 InDesign이나 Photoshop 같은 전문 레이아웃 도구는 앨범 한 페이지에 베스트 컷 네 장을 배치하는 데만 수십 번의 클릭이 필요합니다.</p>\n"
                '<p><strong><a href="/ko/">Flipic Lens</a></strong>의 <strong>콜라주 스튜디오</strong>(도구 › 콜라주 스튜디오, '
                "v1.0.94부터 '최근 콜라주' 자동 초안 저장 지원)는 사진작가가 Mac에서 셀렉한 컷을 바로 조합해 납품하는 흐름에 맞춰 설계되었습니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="종이 질감 배경 위에 2×2 부분 격자 그룹, 픽셀 간격·테두리·정렬 제어, 재사용 가능한 출력 보관함 항목을 띄운 Flipic Lens 콜라주 스튜디오 화면" width="1600" height="1018" loading="lazy" decoding="async">'
                "<figcaption>자유 캔버스에서 사진 4장만 드래그로 선택해 다른 레이어는 그대로 둔 채 부분 2×2 격자를 적용하고, ⌘G로 그룹화해 여백·테두리를 조절한 뒤 출력 보관함에 저장해 재사용할 수 있습니다.</figcaption></figure>\n"
                "<h2>작업 목적에 따라 고르는 3가지 콜라주 모드</h2>\n"
                "<table><thead><tr><th>모드</th><th>추천 용도</th><th>핵심 기능</th><th>무료 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>기본 격자 (Template Grids)</td><td>인스타그램 캐러셀, 4분할·9분할 시안, 균형 잡힌 분할 컷</td><td>정확한 픽셀 여백 및 간격, 얇은 흑백 테두리, 모서리 둥글기, 부드러운 그림자</td><td>무료 (원본 해상도 내보내기 포함)</td></tr>\n"
                "<tr><td>긴 스트립 (Long Strip)</td><td>세로 스토리텔링 포토 에세이, 파노라마·가로 연결 스트립</td><td>세로·가로 이어 붙이기, 통일된 외곽 여백 및 컷 간격, 화질 손실 없는 출력</td><td>무료</td></tr>\n"
                '<tr><td>자유 캔버스 (Freeform Canvas)</td><td>웨딩 앨범 펼침면, 커스텀 배경 포스터, 혼합 다중 그리드 페이지</td><td>드래그 영역 선택, 배경·다른 사진 유지한 채 부분 <code>2×2</code> / <code>3×2</code> / <code>3×3</code>·사용자 지정 격자 적용, <code>⌘G</code> 그룹화, 이중 클릭 구도 조절·교체, 출력 보관함 재사용, 사용자 배경 라이브러리</td><td><a href="/ko/pro/">Pro</a> (7일 무료 체험 포함)</td></tr>\n'
                "</tbody></table>\n"
                "<h2>자유 캔버스로 빠르고 깔끔하게 레이아웃을 잡는 4단계</h2>\n"
                "<ol>\n"
                "<li><strong>배경과 다른 사진은 그대로 둔 채 일부만 부분 격자 적용:</strong> 캔버스에 커스텀 배경과 사진 10장이 이미 놓여 있어도 "
                "원하는 4장만 마우스로 드래그 선택해 <code>2×2</code>(또는 <em>대표 1장 + 디테일 3장</em> 추천 프리셋)를 누르면 "
                "선택한 4장만 편집 가능한 격자 그룹으로 정렬되고 배경과 나머지 사진은 움직이지 않습니다.</li>\n"
                "<li><strong>이중 클릭으로 프레임 안에서 구도 조절 및 사진 교체:</strong> 프레임 크기와 내부 사진 크롭이 독립적으로 동작합니다. "
                "프레임을 이중 클릭해 스크롤로 확대·축소하거나 드래그로 위치를 맞추고, 사진 보관함에서 다른 컷을 끌어다 놓으면 테두리·모서리 둥글기·프레임 비율을 유지한 채 사진만 바뀝니다.</li>\n"
                "<li><strong>단축키 기반 그룹화(<kbd>⌘G</kbd>)와 정밀 정렬:</strong> <kbd>⌘G</kbd> / <kbd>⇧⌘G</kbd>로 그룹 묶기·해제, "
                "<kbd>⌘A</kbd>로 전체 선택, <kbd>Space+드래그</kbd>로 캔버스 이동, <kbd>⌘0</kbd>으로 화면 맞춤을 지원하며 등간격 스냅 가이드로 손쉽게 줄을 맞출 수 있습니다.</li>\n"
                "<li><strong>출력 보관함 그룹 재사용 &amp; '최근 콜라주' 자동 초안 저장:</strong> 완성한 펼침면이나 다중 사진 그룹을 출력 보관함에 저장해 두면 "
                "나중에 납작한 이미지가 아닌 편집 가능한 그룹 그대로 다시 꺼내 쓸 수 있습니다. 또한 v1.0.94부터 작업 중인 초안이 로컬에 자동 저장되어 창을 닫았다가 다시 열어도 '최근 콜라주'에서 이어서 편집할 수 있습니다.</li>\n"
                "</ol>\n"
                '<p>여러 장의 사진을 한 페이지에 담아 인쇄하거나 PDF 밀착 인화지로 내보내려면 무료 <a href="/ko/guides/print-multiple-photos-one-page-contact-sheet-mac/">Mac 여러 장 한 페이지 인쇄 및 PDF 밀착 인화지(⌘P)</a> 가이드를, '
                '파일 형식 변환이 필요하다면 <a href="/ko/guides/batch-convert-heic-to-jpg-mac/">HEIC → JPG 일괄 변환</a> 가이드를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens 뷰어 또는 Pro 워크벤치에서 사진을 고른 뒤 도구 › 콜라주 스튜디오를 엽니다.",
                "무료 기본 격자 또는 가로·세로 긴 스트립을 선택해 픽셀 여백과 테두리를 맞추고 고해상도로 내보냅니다.",
                "자유 캔버스(Pro / 7일 체험)로 전환해 사용자 배경 라이브러리를 추가하고, 일부 사진만 드래그 선택해 2×2·3×2·3×3 부분 격자와 ⌘G 그룹을 구성합니다.",
                "완성된 그룹을 출력 보관함에 저장해 재사용하고, 미완성 작업은 '최근 콜라주' 자동 저장 초안에서 이어서 편집합니다.",
            ],
            "faq": [
                (
                    "콜라주 스튜디오에서 무료 기능과 Pro 기능의 차이는 무엇인가요?",
                    "기본 격자 레이아웃, 가로·세로 긴 스트립, 픽셀 단위 간격·테두리 설정, 고해상도 내보내기는 모두 무료입니다. Pro는 자유 캔버스, 부분 2×2/3×2/3×3 격자 적용, ⌘G 편집 가능 그룹, 사용자 배경 라이브러리, 출력 보관함 그룹 재사용을 제공하며 모든 다운로드에 7일 무료 체험이 포함됩니다.",
                ),
                (
                    "창을 닫거나 앱을 종료하면 작업 중이던 콜라주가 사라지나요?",
                    "아니요. v1.0.94부터 콜라주 스튜디오가 작업 중인 레이아웃을 로컬에 자동 저장하므로 '최근 콜라주'에서 위치, 크롭, 그룹, 배경 상태 그대로 다시 이어서 작업할 수 있습니다.",
                ),
                (
                    "내가 가진 텍스처나 스튜디오 배경 폴더를 배경 라이브러리에 추가할 수 있나요?",
                    "네. 배경 라이브러리 탭에서 + 폴더 추가 또는 + 이미지 추가를 누르면 되며, 영구 접근 북마크를 저장해 macOS가 폴더 권한을 매번 다시 묻지 않습니다.",
                ),
            ],
        },
        # 17. check-shutter-count-serial-copyright-proof-mac
        {
            "path": "/ko/guides/check-shutter-count-serial-copyright-proof-mac/",
            "short": "셔터 횟수 · 일련번호 · 저작권 증명",
            "title": "Mac 셔터카운트·시리얼 번호 조회 & 저작권 증명서",
            "title_suffix": False,
            "desc": (
                "Mac에서 카메라 셔터카운트·바디·렌즈 시리얼을 조회(⌘I)하고, 도용 증거용 SHA-256 원본 저작권 증명서를 오프라인 PDF/PNG로 발급하세요."
            ),
            "summary": "⌘I 프로 EXIF 검사기(셔터 횟수·일련번호 검색/고정) 및 100% 오프라인 원본 저작권 증명서",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>중고 카메라 바디를 구매하기 전 실제 셔터 횟수(셔터 카운트)를 확인하거나, 같은 기종 두 대의 바디로 찍은 웨딩 촬영본을 구분하거나, "
                "무단 도용 증거 확보 및 신고(DMCA·플랫폼 이의 제기)를 위해 원본 촬영 증빙을 제출해야 할 때 낯선 웹사이트에 고해상도 RAW 파일을 올리는 것은 느리고 보안상 불안합니다.</p>\n"
                '<p><a href="/ko/">Flipic Lens</a>는 무료 <kbd>I</kbd> 기본 정보 패널에 더해, '
                '<a href="/ko/pro/">Pro</a> 업그레이드(7일 무료 체험 포함)에서 <kbd>⌘I</kbd> <strong>프로 EXIF 검사기</strong>와 '
                "클릭 한 번으로 생성하는 100% 오프라인 <strong>원본 저작권 증명서</strong>를 제공합니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="NIKON Z 8 바디 일련번호, 셔터 횟수 42,857회, NIKKOR 렌즈 일련번호를 검색해 사이드바에 고정한 Flipic Lens 프로 EXIF 검사기 화면" width="1680" height="1338" loading="lazy" decoding="async">'
                "<figcaption>⌘I를 눌러 셔터 횟수, 일련번호, AF, ISO 등 모든 EXIF·MakerNotes 태그를 실시간 검색하고, 자주 확인하는 항목은 기본 정보 사이드바에 고정할 수 있습니다.</figcaption></figure>\n"
                "<h2>⌘I 프로 EXIF 검사기: 셔터 횟수·일련번호 검색 및 사이드바 고정</h2>\n"
                "<ul>\n"
                "<li><strong>MakerNotes 및 모든 원시 태그 실시간 검색:</strong> <em>셔터(shutter)</em>, <em>일련번호(serial)</em>, <em>AF</em>, <em>ISO</em> 같은 키워드로 "
                "핵심 항목, 장비 및 셔터, 노출 및 초점, 이미지 및 색상, 저작권 및 위치, MakerNotes, 전체 원시 태그 등 6개 분류를 즉시 필터링합니다.</li>\n"
                "<li><strong>무료 <kbd>I</kbd> 기본 정보 패널에 Pro 항목 고정:</strong> 바디 일련번호, 렌즈 일련번호, 셔터 횟수, 초점 모드 옆의 핀 아이콘을 누르면 "
                "일상 셀렉 중 여는 <kbd>I</kbd> 기본 정보 사이드바에 해당 값이 고정되어 <kbd>←</kbd> <kbd>→</kbd> 방향키로 넘길 때마다 실시간으로 갱신됩니다.</li>\n"
                "</ul>\n"
                "<h2>100% 오프라인 원본 저작권 증명서 생성</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="전체 증빙 모드와 공개용 마스킹 모드, 장비 지문, 동일 바디 연속 인접 컷 매칭 및 PDF·PNG 내보내기를 제공하는 Flipic Lens 원본 저작권 증명서 생성 화면" width="1920" height="1458" loading="lazy" decoding="async">'
                "<figcaption>프로 EXIF 창 우측 상단의 '저작권 증명서 생성…'을 누르면 동일 바디의 연속 인접 컷과 SHA-256 해시를 묶어 서버 전송 없이 PDF·PNG 증빙 시트로 내보냅니다.</figcaption></figure>\n"
                "<p>프로 EXIF 창 오른쪽 위의 <strong>저작권 증명서 생성…</strong>을 클릭하면 Mac 안에서 곧바로 증빙 문서를 작성할 수 있습니다.</p>\n"
                "<ol>\n"
                "<li><strong>전체 증빙 모드 vs 공개용 마스킹 모드:</strong> 플랫폼 저작권 분쟁·법적 소명용 <em>전체 증빙(Full)</em> 모드에서는 바디·렌즈 일련번호와 GPS 좌표를 온전히 포함하고, "
                "SNS·커뮤니티 공개 게시용 <em>공개용 마스킹(Masked)</em> 모드를 고르면 일련번호 가운데 자릿수(예: <code>608****34</code>)를 가리고 GPS 좌표를 자동 제외합니다.</li>\n"
                "<li><strong>동일 바디 연속 인접 컷 자동 매칭:</strong> 같은 폴더 안에서 해당 작업물 직전·직후에 동일한 카메라 바디로 촬영한 미공개 인접 컷을 자동으로 짝지어 "
                "연속 셔터 번호 흐름(예: <code>#42,856</code> → 대상 컷 <code>#42,857</code> → <code>#42,858</code>)을 함께 제시합니다.</li>\n"
                "<li><strong>SHA-256 원본 해시 &amp; 즉시 내보내기:</strong> 원본 해상도, 촬영 타임라인, 파일 SHA-256 지문을 문서에 담아 이미지 복사, PDF 내보내기, PNG 저장으로 바로 출력합니다.</li>\n"
                "</ol>\n"
                "<p>반대로 고객에게 완성본을 전달하기 전 GPS나 바디·렌즈 일련번호를 지우고 싶다면 무료 <kbd>⌘S</kbd> 내보내기 및 형식 일괄 변환에서 독립 체크박스로 제거할 수 있습니다. "
                'IPTC 제목·캡션을 확인하려면 <kbd>I</kbd>를 누르거나 <a href="/ko/guides/read-iptc-caption-mac/">Mac에서 IPTC 캡션 읽기</a> 가이드를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 카메라 원본 JPEG 또는 RAW 파일을 열고 ⌘I를 눌러 프로 EXIF 검사기를 실행합니다.",
                "shutter, serial, AF, ISO 등으로 검색해 셔터 횟수와 바디·렌즈 일련번호를 확인하고 필요한 항목은 핀 아이콘으로 사이드바에 고정합니다.",
                "'저작권 증명서 생성…'을 클릭해 전체 증빙 또는 공개용 마스킹 모드를 선택하고, 동일 바디 연속 인접 컷과 SHA-256 해시를 확인한 뒤 PDF·PNG·복사로 내보냅니다.",
            ],
            "faq": [
                (
                    "모든 사진 파일에서 셔터 횟수와 렌즈 일련번호를 볼 수 있나요?",
                    "카메라 MakerNotes 메타데이터가 살아 있는 원본 파일(Nikon, Sony, Canon, Fujifilm 등의 무손실 RAW 또는 카메라 원본 JPEG)에서만 확인할 수 있습니다. 메신저나 SNS를 거쳐 재압축된 파일은 MakerNotes가 삭제되어 있을 수 있습니다.",
                ),
                (
                    "저작권 증명서를 만들 때 미공개 RAW 파일이나 일련번호가 외부 서버로 전송되나요?",
                    "절대 전송되지 않습니다. 메타데이터 파싱, 동일 바디 연속 인접 컷 매칭, SHA-256 해시 계산, PDF/PNG 생성까지 모두 Mac 로컬에서 100% 오프라인으로 처리됩니다.",
                ),
                (
                    "공개용 마스킹 모드로 내보내면 일련번호와 집 위치 GPS가 안전하게 가려지나요?",
                    "네. 공개용 마스킹 모드는 바디·렌즈 일련번호 중간 자리를 자동으로 마스킹 처리하고 GPS 좌표를 문서에서 완전히 빼면서 촬영 타임라인과 연속 인접 컷 증빙은 그대로 유지합니다.",
                ),
            ],
        },
        # 18. print-multiple-photos-one-page-contact-sheet-mac
        {
            "path": "/ko/guides/print-multiple-photos-one-page-contact-sheet-mac/",
            "short": "여러 장 인쇄 · PDF 밀착 인화지",
            "title": "Mac 사진 여러 장 한 페이지 인쇄 & PDF 모아찍기",
            "title_suffix": False,
            "desc": (
                "Mac에서 ⌘P로 사진 여러 장 한 페이지 모아찍기(1~16장), 파일명 인쇄, 여백 조절 및 PDF 밀착 인화지 저장까지 무료로 활용하세요."
            ),
            "summary": "무료 네이티브 ⌘P 일괄 인쇄 및 밀착 인화지(페이지당 1~16장 · 파일명 · PDF 저장)",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>macOS 기본 미리보기(Preview)는 한 페이지에 사진 한 장씩 출력하기는 깔끔하지만, 선택한 4장·9장·16장을 한 장의 밀착 인화지(Contact Sheet)로 묶고 "
                "각 사진 아래에 파일명을 넣어 인쇄하거나 여러 페이지 PDF로 저장하려면 Lightroom 인쇄 모듈을 켜거나 번거로운 우회 방법을 써야 합니다.</p>\n"
                '<p><a href="/ko/">Flipic Lens</a>에서는(기본 뷰어와 Pro 워크벤치 모두 무료) 원하는 사진들을 고른 뒤 <kbd>⌘P</kbd>를 누르면 '
                "다중 사진 인쇄와 PDF 밀착 인화지에 맞춘 네이티브 macOS 인쇄 대화상자가 바로 열립니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}multi-print-en.webp" alt="A4 한 페이지에 4장 배치, 전체 맞춤 및 채워 자르기 전환, 파일명 인쇄 옵션, 좌측 하단 PDF 저장 메뉴가 표시된 Flipic Lens 네이티브 macOS 인쇄 창" width="2040" height="1340" loading="lazy" decoding="async">'
                "<figcaption>사진을 선택한 뒤 ⌘P를 누르면 페이지당 1/2/4/6/9/16장, 여백, 전체 맞춤 vs 채워 자르기, 자동 회전, 사진 아래 파일명 인쇄를 고르거나 왼쪽 아래 PDF 메뉴로 바로 저장할 수 있습니다.</figcaption></figure>\n"
                "<h2>4단계로 밀착 인화지 인쇄 및 PDF 저장하기</h2>\n"
                "<ol>\n"
                "<li><strong>인쇄할 사진 선택:</strong> 하단 필름스트립에서 <kbd>⌘</kbd> 또는 <kbd>⇧</kbd> 키를 누른 채 원하는 사진을 고르거나, "
                "별점으로 채택 컷만 필터링한 뒤 <kbd>⌘A</kbd>로 한꺼번에 선택합니다.</li>\n"
                "<li><strong><kbd>⌘P</kbd>로 네이티브 인쇄 패널 열기:</strong> 대용량 RAW 파일 여러 장을 선택해도 비동기 백그라운드 미리보기 렌더링 덕분에 "
                "인쇄 창이 멈추지 않고 곧바로 열립니다.</li>\n"
                "<li><strong>Flipic Lens 인쇄 옵션에서 레이아웃 세부 조정:</strong>\n"
                "<ul>\n"
                "<li><strong>페이지당 사진 수:</strong> <code>1</code>, <code>2</code>, <code>4</code>, <code>6</code>, <code>9</code>, <code>16장</code> 중 선택합니다.</li>\n"
                "<li><strong>크기 조절:</strong> 잘림 없이 전부 넣는 <code>전체 맞춤(Fit Entire Image)</code> 또는 칸에 꽉 채우는 <code>채워 자르기(Fill &amp; Crop)</code>를 고릅니다.</li>\n"
                "<li><strong>여백 및 방향:</strong> 기본·좁게·여백 없음 옵션과 세로·가로 사진이 섞여 있을 때 용지에 맞춰 돌리는 <em>용지에 맞게 각 사진 자동 회전</em>을 제공합니다.</li>\n"
                "<li><strong>사진 아래 파일명 인쇄:</strong> 클라이언트 시안 확인표나 촬영 보관용 인화지를 만들 때 파일명을 각 컷 하단에 깔끔하게 표시합니다.</li>\n"
                "</ul></li>\n"
                "<li><strong>프린터로 출력하거나 <code>PDF</code> › <code>PDF로 저장…</code> 클릭:</strong> 물리적 프린터가 연결되어 있지 않아도 "
                "여러 페이지로 나뉜 고해상도 PDF 밀착 인화지를 즉시 만들 수 있습니다.</li>\n"
                "</ol>\n"
                '<p>사진 한 장 아래에 카메라·렌즈·노출 값을 넣은 장식용 프레임이 필요하다면 무료 EXIF 프레임(<kbd>⇧B</kbd>)을, '
                '자유로운 다중 그리드와 앨범 레이아웃을 원한다면 <a href="/ko/guides/mac-photo-collage-maker-grid-freeform/">Mac 콜라주 스튜디오 가이드</a>를, '
                '먼저 베스트 컷을 고르는 방법은 <a href="/ko/guides/cull-photos-on-mac/">Mac에서 수백 장 행사 사진 셀렉하기</a>를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens 필름스트립이나 워크벤치에서 인쇄할 사진을 1장 이상 선택합니다(별점 필터링 후 ⌘A 전체 선택 지원).",
                "⌘P를 눌러 네이티브 인쇄 패널을 열고 페이지당 1/2/4/6/9/16장, 전체 맞춤/채워 자르기, 여백, 자동 회전, 사진 아래 파일명 인쇄를 설정합니다.",
                "프린터로 바로 인쇄하거나 인쇄 창 왼쪽 아래의 PDF › PDF로 저장…을 눌러 다중 페이지 PDF 밀착 인화지로 저장합니다.",
            ],
            "faq": [
                (
                    "프린터가 연결되어 있지 않아도 PDF 밀착 인화지를 저장할 수 있나요?",
                    "네. macOS의 ⌘P 인쇄 대화상자 왼쪽 아래에 기본 포함된 PDF › PDF로 저장… 메뉴는 프린터 연결 여부와 무관하게 바로 사용할 수 있습니다.",
                ),
                (
                    "고용량 카메라 RAW 파일을 수십 장 선택하고 ⌘P를 누르면 앱이 멈추지 않나요?",
                    "v1.0.91부터 인쇄 크기에 맞춘 비동기 미리보기를 백그라운드에서 불러오므로 대용량 사진 묶음에서도 창이 끊김 없이 부드럽게 열립니다.",
                ),
                (
                    "여러 장 일괄 인쇄와 PDF 밀착 인화지는 유료 Pro 기능인가요?",
                    "아니요. ⌘P로 페이지당 1~16장을 배치해 인쇄하거나 파일명을 넣어 PDF 밀착 인화지로 저장하는 기능은 모두 완전 무료입니다.",
                ),
            ],
        },
        # 19. mac-image-viewer-psd-ico-icns-webp-avif-finder-icons
        {
            "path": "/ko/guides/mac-image-viewer-psd-ico-icns-webp-avif-finder-icons/",
            "short": "46종+ 포맷 · Finder 아이콘",
            "title": "Mac PSD·WebP·AVIF·ICO·RAW 뷰어 & 아이콘",
            "title_suffix": False,
            "desc": (
                "Mac에서 PSD·WebP·AVIF·ICO·ICNS·26종 카메라 RAW 등 46종+ 포맷을 한 번에 열고 18종 Finder 컬러 아이콘을 적용해 보세요."
            ),
            "summary": "46종+ 이미지·RAW 포맷, 18종 Finder 컬러 아이콘, 선택형 포맷 배지, macOS 12+ 지원",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>디자이너나 사진작가의 Mac 폴더에는 <code>.psd</code> 시안, 웹용 <code>.webp</code>·<code>.avif</code>, Windows <code>.ico</code>와 Apple <code>.icns</code> 아이콘, "
                "움직이는 GIF, 라이브 포토, 그리고 카메라 RAW 파일이 한데 섞여 있는 경우가 많습니다. Finder에서는 아이콘이 비슷비슷해 보이고 "
                "기본 미리보기에서는 형식이 바뀔 때마다 흐름이 끊기기 쉽습니다.</p>\n"
                '<p><a href="/ko/">Flipic Lens</a>는 아무 파일이나 한 번 더블클릭해 방향키로 <strong>46종 이상의 이미지 및 카메라 RAW 포맷</strong>을 끊김 없이 넘겨 볼 수 있으며, '
                "기본 뷰어로 지정하면 <strong>18종 Finder 컬러 문서 아이콘</strong>과 앱 내부의 선택형 포맷 컬러 배지가 색상을 맞춰 깔끔하게 구분해 줍니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}format-badges-en.webp" alt="JPG, PNG, HEIC, ARW, WEBP, TIFF, GIF, BMP, JP2, PSD, AVIF, EXR, TGA 썸네일 모서리에 포맷별 컬러 배지가 표시된 Flipic Lens 화면" width="2880" height="1800" loading="lazy" decoding="async">'
                "<figcaption>설정 › 보기에서 포맷 배지를 켜면 각 포맷을 색상으로 즉시 구분할 수 있으며, 이 배지 색상은 18종의 Finder 문서 아이콘과 동일하게 맞춰져 있습니다.</figcaption></figure>\n"
                "<h2>macOS 12+에서 기본 지원하는 46종 이상 포맷</h2>\n"
                "<table><thead><tr><th>분류</th><th>지원 확장자</th><th>특징</th></tr></thead><tbody>\n"
                "<tr><td>일상 · 최신 웹 포맷</td><td><code>JPG</code> / <code>JPEG</code> / <code>JPE</code>, <code>PNG</code>, <code>HEIC</code> / <code>HEIF</code>, <code>WebP</code>, <code>AVIF</code>, <code>JPEG XL (.jxl)</code></td><td>iPhone HDR 사진 트루 HDR 재생 지원 (<code>JXL</code>은 macOS 14 이상 필요)</td></tr>\n"
                "<tr><td>디자인 · 아이콘 · VFX 포맷</td><td><code>PSD</code>, <code>TIFF</code> / <code>TIF</code>, <code>ICO</code>, <code>ICNS</code>, <code>BMP</code>, <code>JP2</code>, <code>TGA</code>, <code>OpenEXR (.exr)</code>, <code>Radiance HDR (.hdr)</code></td><td>방향 및 투명 채널 유지 + 시스템이 읽을 수 있는 기타 이미지 타입 폴백 디코딩</td></tr>\n"
                "<tr><td>26종 카메라 RAW 포맷</td><td><code>ARW</code>, <code>CR3</code>, <code>CR2</code>, <code>NEF</code>, <code>RAF</code>, <code>DNG</code>, <code>ORF</code>, <code>RW2</code>, <code>PEF</code>, <code>SRW</code>, <code>NRW</code>, <code>CRW</code>, <code>SR2</code>, <code>SRF</code>, <code>3FR</code>, <code>FFF</code>, <code>IIQ</code>, <code>ERF</code>, <code>RWL</code>, <code>MRW</code>, <code>KDC</code>, <code>DCR</code>, <code>MEF</code>, <code>MOS</code>, <code>GPR</code>, <code>X3F</code></td><td>외장하드에서도 빠른 4MB 내장 미리보기 스캔 + <code>0</code> 키로 원본 100% 확대</td></tr>\n"
                "<tr><td>애니메이션 · 동반 동영상</td><td><code>움직이는 GIF</code>, <code>라이브 포토</code>, <code>MP4</code> / <code>MOV</code> / <code>M4V</code></td><td>라이브 포토 <code>.MOV</code> 및 DJI·GoPro·Sony 동반 영상 파일 이름 변경/이동/삭제 연동</td></tr>\n"
                "</tbody></table>\n"
                "<h2>18종 Finder 컬러 아이콘 &amp; 선택 가능한 포맷 배지</h2>\n"
                "<ul>\n"
                "<li><strong>기본 뷰어 설정 시 18종 Finder 컬러 아이콘 자동 적용:</strong> 설정(<kbd>⌘,</kbd>) › 일반에서 <em>기본 뷰어로 설정</em>을 클릭하면 "
                "JPG, PNG, HEIC, RAW, WebP, AVIF, JXL, GIF, PSD, TIFF, BMP, JP2, ICO, ICNS, TGA, EXR, HDR 및 기타 이미지에 18가지 고유 컬러 문서 아이콘이 적용됩니다.</li>\n"
                "<li><strong>기본값은 깔끔하게 꺼짐, 필요할 때만 켜는 포맷 배지:</strong> 사진 감상을 방해하지 않도록 뷰어 모서리 포맷 컬러 배지와 썸네일 RAW 배지는 기본 꺼짐 상태입니다. "
                "원할 때 언제든 <em>설정 › 보기</em>에서 켜고 위치(왼쪽 아래·오른쪽 위·오른쪽 아래)와 RAW 표기 방식(<code>CR3</code>·<code>ARW</code> 또는 <code>RAW</code>)을 바꿀 수 있습니다.</li>\n"
                "<li><strong>macOS 12+ Apple silicon / Intel 유니버설 지원 &amp; 확장자 불일치 감지:</strong> M1~M4 Apple silicon과 Intel Mac(macOS 12 Monterey 이상, JXL은 macOS 14+) 모두에서 동작하며, "
                "실제는 WebP나 PNG인데 <code>.jpg</code>로 잘못 저장된 파일도 헤더를 읽어 자동으로 감지합니다.</li>\n"
                "</ul>\n"
                '<p>카메라 RAW 열람 속도와 외장하드 최적화 팁은 <a href="/ko/guides/view-raw-files-mac/">Mac에서 RAW 파일 빠르게 보는 방법</a> 및 '
                '<a href="/ko/guides/fast-photo-viewer-external-hard-drive-mac/">Mac 외장하드 사진 고속 열람 가이드</a>에서, '
                '다른 뷰어와의 비교는 <a href="/ko/compare/">Mac 사진 뷰어 전체 비교표</a>에서 확인하세요.</p>'
            ),
            "howto": [
                "Flipic Lens 설정(⌘,) › 일반에서 '기본 뷰어로 설정'을 눌러 46종 이상의 포맷 연결과 18종 Finder 컬러 문서 아이콘을 적용합니다.",
                "필요한 경우 설정 › 보기에서 포맷 컬러 배지(기본 꺼짐)를 켜고 모서리 위치 및 RAW 확장자 표시 방식을 선택합니다.",
                "PSD, ICO, ICNS, WebP, AVIF, GIF, 26종 카메라 RAW, MP4/MOV가 섞인 폴더에서 아무 파일이나 열고 ← → 방향키로 한꺼번에 탐색합니다.",
            ],
            "faq": [
                (
                    "앱을 설치했는데 사진 모서리에 컬러 포맷 배지가 바로 보이지 않는 이유는 무엇인가요?",
                    "사진 감상 시 시선을 분산시키지 않기 위해 모서리 포맷 컬러 배지와 필름스트립 RAW 배지는 기본값으로 꺼져 있습니다. 설정 › 보기에서 언제든 원하는 위치로 켤 수 있습니다.",
                ),
                (
                    "Photoshop이 없어도 Windows .ico, Apple .icns, .psd 파일을 바로 열 수 있나요?",
                    "네. 별도의 무거운 편집기 없이도 ICO, ICNS, PSD, TGA, OpenEXR, Radiance HDR, WebP, AVIF 파일을 더블클릭 즉시 열어 보고 폴더 내 다른 이미지와 함께 넘길 수 있습니다.",
                ),
                (
                    "구형 Intel Mac이나 macOS 12 Monterey에서도 사용할 수 있나요?",
                    "네. Flipic Lens는 Apple silicon(M 시리즈)과 Intel Mac을 모두 지원하는 유니버설 앱으로 macOS 12 이상에서 동작합니다(JPEG XL 포맷 디코딩만 macOS 14 이상 필요).",
                ),
            ],
        },
        # 20. exif-photo-frame-mac
        {
            "path": "/ko/guides/exif-photo-frame-mac/",
            "short": "Mac EXIF 포토 프레임",
            "title": "Mac 사진 EXIF 프레임·카메라 정보 테두리 넣기",
            "title_suffix": False,
            "desc": (
                "Mac에서 사진에 카메라·렌즈·조리개·셔터·ISO EXIF 정보와 흰색·검정·블러 테두리 프레임을 무료로 넣고 일괄 내보내기(⇧B/⌘S)하세요."
            ),
            "summary": "Mac에서 카메라·렌즈·노출 EXIF 정보가 자동 조판되는 무료 사진 테두리 프레임 만들기",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                '<p>인스타그램이나 포트폴리오, 인화 시안용 사진을 공유할 때 하단 여백에 카메라·렌즈·노출 정보를 깔끔하게 넣은 흰색·검정 테두리 프레임은 클래식한 연출법입니다. '
                "모바일 앱으로 하려면 AirDrop으로 파일을 옮기다 화질이 떨어지기 쉽고, Photoshop 템플릿을 매번 띄우는 것도 번거롭습니다. "
                'Mac용 <a href="/ko/">Flipic Lens</a>에서는 사진을 보다가 <kbd>⇧B</kbd>를 누르면 즉시 EXIF 프레임을 입혀 무료로 내보낼 수 있습니다.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="산토리니 사진에 흰색 테두리와 SONY ILCE-7M4, FE 35mm F1.4 GM, 35mm f/8 1/2000s ISO 100 정보가 배치된 Flipic Lens EXIF 프레임 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧B를 눌러 라이브 테두리 바를 열고 '사진 정보'에 체크하면 저장 전 정확한 출력 픽셀 크기까지 미리 확인할 수 있습니다.</figcaption></figure>\n"
                "<h2>자동으로 조판되는 EXIF 촬영 정보</h2>\n"
                "<p>'사진 정보'를 선택하면 Flipic Lens가 파일 헤더에서 직접 메타데이터를 읽어 오므로 손으로 입력할 필요가 없습니다.</p>\n"
                "<ul>\n"
                "<li><strong>왼쪽 하단:</strong> 카메라 바디(<code>SONY ILCE-7M4</code>, <code>Canon EOS R5</code>, <code>NIKON Z 8</code>, <code>FUJIFILM X-T5</code> 등)와 렌즈 모델(<code>FE 35mm F1.4 GM</code> 등)</li>\n"
                "<li><strong>오른쪽 하단:</strong> 초점거리, 조리개, 셔터 속도, ISO(<code>35mm · ƒ/8 · 1/2000s · ISO 100</code>) 및 촬영 날짜</li>\n"
                "<li><strong>자동 명암 대비:</strong> 흰색·밝은 커스텀 배경에는 어두운 글씨, 검정·어두운 배경에는 밝은 글씨를 자동으로 맞춥니다.</li>\n"
                "</ul>\n"
                "<h2>지원 화면 비율 및 배경 스타일</h2>\n"
                "<ul>\n"
                "<li><strong>화면 비율:</strong> 원본 비율(균일 여백), <code>4:5</code>(인스타그램 세로형), <code>1:1</code>, <code>3:4</code>, <code>16:9</code>, <code>9:16</code> 및 사용자 지정 비율·픽셀 크기</li>\n"
                "<li><strong>배경 채우기:</strong> 흰색, 검정, 사진 블러 배경(가로 사진을 세로 4:5 프레임에 담을 때 유용), 사용자 지정 색상</li>\n"
                "<li><strong>안전한 사본 저장:</strong> 원본 해상도 유지 또는 긴 변 제한(예: 2048px, 1440px)을 지원하며 <strong>원본 JPEG와 RAW 파일은 절대 덮어쓰지 않습니다.</strong></li>\n"
                "</ul>\n"
                "<h2>단일 사진 &amp; 폴더 일괄 EXIF 프레임 적용</h2>\n"
                "<ol>\n"
                "<li><strong>단일 사진:</strong> 뷰어에서 <kbd>⇧B</kbd>를 눌러 비율·배경색·여백 너비를 고르고 '사진 정보'를 체크한 뒤 <kbd>Return</kbd> 키로 사본을 저장합니다. 마지막 설정이 다음에도 기억됩니다.</li>\n"
                "<li><strong>촬영본 전체 한 번에 처리:</strong> <kbd>1</kbd>~<kbd>5</kbd> 별점이나 <kbd>P</kbd> 채택 표시로 베스트 컷을 거른 뒤 내보내기(<kbd>⌘S</kbd>) 또는 형식 일괄 변환(<kbd>⇧⌘C</kbd>)에서 테두리 + 사진 정보를 켜고 새 하위 폴더로 내보냅니다.</li>\n"
                '<li><strong>원키 납품 프리셋:</strong> 자주 쓰는 인스타그램 규격(예: 4:5 흰색 EXIF 프레임 + 2048px + GPS 제거)은 <a href="/ko/pro/">Pro 내보내기 프리셋</a>으로 저장해 <kbd>⌥⌘1</kbd> 단축키 한 번으로 실행할 수 있습니다.</li>\n'
                "</ol>\n"
                '<p>프레임을 입히기 전에 초점과 노출을 점검하려면 <a href="/ko/guides/check-focus-histogram-zebra-mac/">Mac에서 포커스 피킹·AF 측거점·히스토그램 점검하기</a> 가이드를 확인하세요.</p>'
            ),
            "howto": [
                "Mac용 Flipic Lens에서 JPEG, HEIC, PNG 또는 카메라 RAW 사진을 엽니다.",
                "⇧B를 눌러 테두리 바를 열고 '사진 정보'에 체크합니다.",
                "화면 비율(원본 균일 여백, 4:5, 1:1 등), 배경 채우기(흰색·검정·블러·커스텀)와 출력 크기를 선택합니다.",
                "Return 키로 프레임 사본을 저장하거나 형식 일괄 변환(⇧⌘C)에서 폴더 전체에 동일한 EXIF 프레임을 적용합니다.",
            ],
            "faq": [
                (
                    "사진에 EXIF 프레임을 넣으면 원본 사진이나 RAW 파일이 변경되나요?",
                    "절대 변경되지 않습니다. Flipic Lens는 항상 테두리 접미사가 붙은 새 사본 파일로 저장하며 원본 JPEG와 RAW 파일은 손대지 않습니다.",
                ),
                (
                    "EXIF 메타데이터가 없는 사진은 어떻게 처리되나요?",
                    "촬영 정보가 없는 파일은 빈 칸이나 깨진 문구 없이 자동으로 건너뛰고 깔끔한 단색 또는 블러 테두리만 생성합니다.",
                ),
                (
                    "EXIF 프레임 사진을 내보낼 때 GPS 위치와 카메라 시리얼 번호를 지울 수 있나요?",
                    "네. 내보내기(⌘S)와 형식 일괄 변환(⇧⌘C)에서 카메라·노출 캡션은 유지한 채 GPS 좌표와 바디·렌즈 일련번호만 개별 체크로 제거할 수 있습니다.",
                ),
                (
                    "EXIF 포토 프레임 기능은 무료인가요?",
                    "네. 단일 사진 프레임(⇧B), 내보내기(⌘S), 형식 일괄 변환(⇧⌘C)의 EXIF 프레임은 모두 무료입니다. 다중 설정을 단축키로 저장하는 내보내기 프리셋(⌥⌘1–⌥⌘9)만 Pro 기능입니다.",
                ),
            ],
        },
        # 21. match-client-photo-list-mac
        {
            "path": "/ko/guides/match-client-photo-list-mac/",
            "short": "고객 목록으로 RAW 원본 찾기",
            "title": "고객 선택 파일명 목록으로 Mac RAW 원본 일괄 찾기",
            "title_suffix": False,
            "desc": (
                "메신저·메일로 받은 고객 사진 번호나 .jpg 목록을 붙여넣어 Mac 폴더에서 일치하는 .ARW·.CR3·.NEF·.RAF RAW 원본을 한 번에 찾으세요."
            ),
            "summary": "고객이 보낸 파일명·뒷자리 번호 목록을 붙여넣어 일치하는 RAW 원본 일괄 추출하기",
            "published": UPDATED,
            "updated": "2026-12-20",
            "body": (
                "<p>웨딩, 인물, 상업 촬영 후 워터마크가 들어간 JPG 시안을 전달하면 고객이 카카오톡이나 이메일로 "
                "“DSC04218, 4252, 4317.jpg, IMG_0899 총 45장 보정 부탁드려요” 같은 목록을 보내오는 경우가 흔합니다. "
                "Finder나 Lightroom에서 수십 개의 파일명을 하나씩 검색해 고르는 작업은 시간이 오래 걸리고 빠뜨리기도 쉽습니다.</p>\n"
                "<h2>수동 파일명 검색이 번거로운 이유</h2>\n"
                "<ul>\n"
                "<li><strong>제각각인 목록 형식:</strong> 전체 파일명(<code>DSC04218.JPG</code>), 뒷자리 숫자(<code>4252</code>), 쉼표, 글머리 기호, 코멘트가 한 문장에 뒤섞여 있습니다.</li>\n"
                "<li><strong>확장자 불일치:</strong> 고객은 <code>.jpg</code> 시안을 보고 고르지만 실제 리터칭에는 <code>.ARW</code>, <code>.CR3</code>, <code>.NEF</code>, <code>.RAF</code> 같은 RAW 원본이 필요합니다.</li>\n"
                "<li><strong>오타 누락 위험:</strong> 고객이 숫자 한 자리를 잘못 적었을 때 수동 검색은 끝난 뒤 미매칭 목록을 따로 확인하기 어렵습니다.</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens로 몇 초 만에 일치하는 RAW 원본 추출하기</h2>\n"
                '<p><a href="/ko/pro/">Flipic Lens Pro</a>(모든 다운로드에 7일 무료 체험 포함)를 사용하면 몇 초 만에 작업을 끝낼 수 있습니다.</p>\n'
                "<ol>\n"
                "<li>Flipic Lens에서 원본 RAW 폴더를 엽니다(또는 워크벤치에서 해당 촬영 프로젝트를 선택합니다).</li>\n"
                "<li>메뉴 막대에서 <strong>사진 › 파일명 목록으로 매칭…</strong>을 선택합니다.</li>\n"
                "<li>이메일이나 메신저에서 복사한 고객의 글 전체를 입력창에 그대로 붙여넣습니다. 쉼표나 설명 문구, <code>.jpg</code> 확장자를 지울 필요가 없습니다.</li>\n"
                "<li>Flipic Lens가 확장자 차이를 자동으로 연결해 주고(<code>DSC04218.jpg</code> → <code>DSC04218.ARW</code>), 뒷자리 번호와 RAW+JPG 페어까지 처리하며 매칭된 파일과 찾지 못한 오타 항목을 명확히 구분해 보여 줍니다.</li>\n"
                "<li>클릭 한 번으로 매칭된 사진만 필터링한 뒤 일괄 채택 표시(<kbd>P</kbd>), 보정 폴더로 RAW 복사(<kbd>⇧⌘E</kbd> → 현재 필터 결과), 또는 Lightroom·Capture One으로 한꺼번에 열기(<kbd>⌘E</kbd>)를 실행합니다.</li>\n"
                "</ol>\n"
                "<h2>시안 전달 전 유용한 워크플로 팁 2가지</h2>\n"
                "<ul>\n"
                "<li>무료 내보내기 워터마크로 JPG 시안을 만들 때 원본 파일명을 유지하거나 <code>{index}</code> 순번 토큰을 넣어 두면 고객이 정확한 컷 번호를 전달하기 쉬워집니다.</li>\n"
                '<li>멀티 카메라 웨딩 촬영이라면 먼저 <a href="/ko/guides/exif-batch-rename-photos-mac/">EXIF 템플릿 일괄 이름 변경</a>을 실행해 두 바디에서 <code>DSC01234</code>처럼 파일명이 겹치지 않게 정리해 두세요.</li>\n'
                "</ul>\n"
                '<p>시안을 보내기 전 1차 셀렉 방법은 <a href="/ko/guides/cull-photos-on-mac/">Mac에서 수백 장의 행사 사진 셀렉하기</a>를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 원본 RAW 파일이 들어 있는 촬영 폴더를 엽니다.",
                "메뉴 막대에서 사진 › 파일명 목록으로 매칭…을 선택합니다.",
                "이메일, 카카오톡, Slack 등에서 받은 고객 목록 텍스트를 쉼표나 .jpg 정리 없이 그대로 붙여넣습니다.",
                "매칭 결과와 미매칭 항목을 확인한 뒤 매칭된 사진만 필터링해 내보내기(⇧⌘E → 현재 필터 결과)하거나 Lightroom·Capture One(⌘E)으로 보냅니다.",
            ],
            "faq": [
                (
                    "고객이 DSC04218.ARW 대신 4218처럼 뒷자리 4자리만 보내도 찾을 수 있나요?",
                    "네. 전체 파일명, 확장자를 뺀 어간 이름, 끝자리 연속 번호 매칭을 모두 지원하며 일치하지 않거나 중복 후보가 있는 항목은 따로 표시해 줍니다.",
                ),
                (
                    ".jpg 파일명 목록으로 폴더 안의 .ARW, .CR3, .NEF, .RAF RAW 파일을 고를 수 있나요?",
                    "네. 확장자 교차 매칭이 기본 내장되어 있으며, RAW+JPG 병합 보기 상태에서도 중복 계산 없이 깔끔하게 RAW 원본을 찾아냅니다.",
                ),
                (
                    "파일명 목록으로 매칭 기능은 무료인가요, Pro인가요?",
                    "구독 없는 일회성 구매인 Flipic Lens Pro에 포함되어 있으며, 모든 다운로드에 7일 무료 체험이 포함되어 있어 실제 납품 작업에 먼저 바로 써 볼 수 있습니다.",
                ),
            ],
        },
        # 22. exif-batch-rename-photos-mac
        {
            "path": "/ko/guides/exif-batch-rename-photos-mac/",
            "short": "EXIF 사진 일괄 이름 바꾸기",
            "title": "Mac 사진 EXIF 촬영일·카메라명 일괄 이름 바꾸기",
            "title_suffix": False,
            "desc": (
                "Mac에서 {date}·{camera}·{focal}·{seq} EXIF 템플릿으로 일괄 이름 바꾸기 및 .xmp·라이브 포토 .MOV 무료 동기화를 안내합니다."
            ),
            "summary": "{date} {camera} {focal} 템플릿으로 .xmp·라이브 포토 .MOV까지 동기화하는 무료 일괄 이름 변경",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>웨딩 멀티 카메라 촬영본을 시간순으로 합치거나, 상업 촬영을 날짜별로 정리하거나, 카메라의 기본 파일명 <code>DSC01234.ARW</code>를 "
                "알아보기 쉬운 이름으로 바꾸려 할 때 macOS Finder의 기본 이름 변경 기능은 두 가지 큰 한계에 부딪힙니다.</p>\n"
                "<ul>\n"
                "<li><strong>EXIF 정보 읽기 불가:</strong> Finder는 촬영 날짜, 카메라 모델, 초점거리를 읽지 못하며 파일 수정 날짜는 디스크 복사 과정에서 쉽게 바뀝니다.</li>\n"
                "<li><strong>동반 파일(사이드카) 분리:</strong> Finder에서 RAW 파일 이름만 바꾸면 옆에 있던 Lightroom <code>.xmp</code> 파일이나 iPhone 라이브 포토의 <code>.MOV</code> 파일이 함께 바뀌지 않아 별점과 보정 기록이 끊어집니다.</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens의 무료 EXIF 템플릿 일괄 이름 변경</h2>\n"
                '<p><a href="/ko/">Flipic Lens</a>에서 폴더를 열고 <kbd>⇧⌘B</kbd>(파일 › 일괄 이름 변경…)를 누르면 완전 무료로 사용할 수 있습니다.</p>\n'
                "<table><thead><tr><th>토큰</th><th>의미</th><th>예시</th></tr></thead><tbody>\n"
                "<tr><td><code>{date}</code></td><td>EXIF 촬영 날짜 (없으면 생성일 사용)</td><td><code>20261123</code></td></tr>\n"
                "<tr><td><code>{time}</code></td><td>EXIF 촬영 시각 HHMMSS (멀티 카메라 동기화에 유용)</td><td><code>143508</code></td></tr>\n"
                "<tr><td><code>{camera}</code></td><td>카메라 모델명</td><td><code>ILCE-7M4</code></td></tr>\n"
                "<tr><td><code>{focal}</code></td><td>초점거리</td><td><code>35mm</code></td></tr>\n"
                "<tr><td><code>{name}</code></td><td>기존 파일명 어간</td><td><code>DSC04218</code></td></tr>\n"
                "<tr><td><code>{seq}</code></td><td>0으로 채워진 일련번호</td><td><code>001</code>, <code>002</code></td></tr>\n"
                "</tbody></table>\n"
                "<h2>5가지 프리셋, 실시간 미리보기 &amp; 동반 파일 동기화</h2>\n"
                "<ol>\n"
                "<li><kbd>⇧⌘B</kbd>를 눌러 5가지 사진 전용 기본 프리셋(<code>{date}_{seq}</code>, <code>{date}_{time}_{seq}</code>, <code>{date}_{camera}_{seq}</code> 등)을 고르거나 원하는 조합을 직접 입력합니다. 일반 접두사만 입력해도 자동으로 번호가 매겨집니다.</li>\n"
                "<li>디스크에 적용하기 전 처음 3개 파일의 실시간 변환 결과를 미리 확인합니다.</li>\n"
                '<li>파일명 중복 충돌을 안전하게 피하며, 같은 이름의 <code>.xmp</code> 사이드카와 라이브 포토 <code>.MOV</code> 파일도 함께 이름이 바뀝니다(<a href="/ko/pro/">Pro</a>에서는 <code>.dop</code>, <code>.pp3</code> 같은 사용자 지정 사이드카 연동도 지원).</li>\n'
                "</ol>\n"
                '<p>멀티 카메라 촬영본을 정리한 뒤 <a href="/ko/guides/match-client-photo-list-mac/">고객 파일명 목록 일괄 매칭</a>과 함께 쓰면 납품 과정에서 파일 번호가 겹칠 일이 없습니다.</p>'
            ),
            "howto": [
                "Flipic Lens에서 사진 폴더를 열고 오른쪽 위 ⇅ 정렬 메뉴에서 촬영 날짜 순으로 정렬합니다.",
                "⇧⌘B를 눌러 일괄 이름 변경 창을 엽니다.",
                "기본 프리셋을 선택하거나 {date}, {time}, {camera}, {focal}, {name}, {seq} 토큰을 조합합니다.",
                "처음 3개 파일의 실시간 미리보기를 확인한 뒤 확정하면 동반 .xmp 및 .MOV 파일도 함께 이름이 변경됩니다.",
            ],
            "faq": [
                (
                    "일괄 이름 변경 시 RAW 파일 옆의 Lightroom .xmp 사이드카 연결도 유지되나요?",
                    "네. 같은 이름의 .xmp 파일과 라이브 포토 .MOV 영상이 자동으로 동일한 새 파일명으로 함께 바뀌므로 Lightroom과 Capture One의 별점과 보정 값이 유지됩니다.",
                ),
                (
                    "폴더에 스크린샷이나 EXIF가 없는 PNG 파일이 섞여 있으면 어떻게 되나요?",
                    "EXIF 촬영 날짜가 없으면 파일 생성일로 자동 대체되며, 카메라나 초점거리 값이 없는 항목은 이중 구분 기호 없이 깔끔하게 생략됩니다.",
                ),
                (
                    "EXIF 템플릿 일괄 이름 변경 기능은 무료인가요?",
                    "네. 공식 홈페이지 버전과 Mac App Store 버전 모두에서 완전 무료입니다.",
                ),
            ],
        },
        # 23. cube-lut-preview-photos-mac
        {
            "path": "/ko/guides/cube-lut-preview-photos-mac/",
            "short": ".cube LUT 미리보기 & 일괄 적용",
            "title": "Mac에서 .cube 3D LUT 사진 미리보기 및 일괄 적용",
            "title_suffix": False,
            "desc": (
                "Mac에서 JPG·RAW 사진을 넘기며 내장 필름 룩이나 17/33/64/65포인트 .cube 3D LUT를 실시간 미리보기(⇧F)하고 일괄 내보내기하세요."
            ),
            "summary": "원본 손상 없이 Mac에서 필름 룩과 커스텀 .cube 3D LUT 실시간 미리보기 및 일괄 적용(⇧F)",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>후지필름 필름 레시피, 소니 Look LUT, DaVinci Resolve <code>.cube</code> 파일을 모아두고 촬영 폴더의 스틸 사진에 어떻게 어울리는지 바로 보거나 "
                "색감을 입혀 일괄 내보내기하려면 보통 Lightroom 프로필로 감싸거나 Photoshop에 한 장씩 불러와야 했습니다. "
                '<a href="/ko/">Flipic Lens</a>에서는 사진을 넘기며 <kbd>⇧F</kbd>를 눌러 원본 파일을 전혀 건드리지 않고 필름 룩과 커스텀 <code>.cube</code> 3D LUT를 실시간 미리보기할 수 있습니다.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}film-en.webp" alt="현재 사진에 대한 10가지 필름 스와치와 강도·그레인·할레이션 슬라이더가 표시된 Flipic Lens 필름 룩 패널" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧F를 눌러 현재 사진의 실시간 스와치를 비교해 보세요. 선택한 룩은 폴더의 다음 사진으로 넘어가도 그대로 유지됩니다.</figcaption></figure>\n"
                "<h2>10종 내장 필름 룩 + 커스텀 .cube 3D LUT 가져오기</h2>\n"
                "<ul>\n"
                "<li><strong>무료 내장 룩 2종:</strong> 'Warm Portrait'와 'Classic B&amp;W'는 강도·그레인·할레이션 슬라이더와 함께 완전 무료입니다.</li>\n"
                "<li><strong>Pro 전체 10종 + 커스텀 <code>.cube</code> 가져오기:</strong> Everyday Warm, Rich Slide, Cool Mint, Fine Color, Cinema Night, Muted Gray, Soft B&amp;W, Coarse B&amp;W 8종과 "
                "직접 보유한 3D <code>.cube</code> LUT(17·33·64·65포인트 테이블 지원, 64 초과 격자 자동 리샘플링) 가져오기가 열리며, 7일 무료 체험 기간 동안 모든 기능을 제한 없이 쓸 수 있습니다.</li>\n"
                "</ul>\n"
                "<h2>실시간 사진 넘기기 미리보기 &amp; 일괄 내보내기</h2>\n"
                "<ol>\n"
                "<li>뷰어에서 <kbd>⇧F</kbd>를 눌러 스와치를 고르거나 <code>.cube</code> 파일을 가져온 뒤 강도, 그레인, 할레이션을 조절합니다.</li>\n"
                "<li>필름 룩이 켜진 상태로 <kbd>←</kbd> <kbd>→</kbd> 방향키로 폴더를 넘겨 봅니다. <kbd>\\</kbd> 키를 누르고 있으면 언제든 원본과 비교할 수 있고, <kbd>G</kbd> 키로 켜고 끄며, <kbd>,</kbd> / <kbd>.</kbd> 키로 룩을 순서대로 바꿀 수 있습니다.</li>\n"
                '<li>한 장만 저장하려면 \'사본 저장…\'을 누르고(EXIF·캡션·GPS 유지), 폴더 전체에 일괄 적용하려면 내보내기(<kbd>⌘S</kbd>), 형식 일괄 변환(<kbd>⇧⌘C</kbd>) 또는 <a href="/ko/pro/">Pro 내보내기 프리셋(⌥⌘1–⌥⌘9)</a>에서 해당 룩이나 LUT를 선택해 한 번에 내보냅니다.</li>\n'
                "</ol>\n"
                '<p>내보낼 때 <a href="/ko/guides/exif-photo-frame-mac/">EXIF 포토 프레임(⇧B)</a>과 워터마크까지 한 번에 함께 적용할 수도 있습니다.</p>'
            ),
            "howto": [
                "Flipic Lens에서 촬영 폴더를 열고 ⇧F를 눌러 필름 룩 패널을 엽니다.",
                "내장 필름 룩을 고르거나 17/33/64/65포인트 .cube 3D LUT 파일을 가져옵니다.",
                "강도·그레인·할레이션 슬라이더를 맞추고 ← → 방향키로 사진을 넘기며 실시간 효과를 확인합니다(\\ 키를 누르면 원본 비교).",
                "단일 사진은 '사본 저장…'으로 저장하고, 폴더 전체 일괄 적용은 형식 일괄 변환(⇧⌘C) 또는 내보내기 프리셋에서 실행합니다.",
            ],
            "faq": [
                (
                    "어떤 크기의 .cube 3D LUT를 지원하며 원본 파일이 수정되나요?",
                    "표준 3D .cube 파일(17, 33, 64, 65포인트 큐브)이 바로 동작하며 64 초과 격자는 자동으로 리샘플링됩니다. 미리보기는 100% 비파괴 방식이므로 원본 JPEG나 RAW는 절대 수정되지 않습니다.",
                ),
                (
                    "동영상, 움직이는 GIF, HDR 사진에도 필터가 적용되나요?",
                    "아니요. 색공간 왜곡을 막기 위해 동영상, 움직이는 이미지, HDR 사진은 자동으로 건너뛰고 원본을 유지합니다.",
                ),
                (
                    "어떤 필름 룩이 무료이고 어떤 기능이 Pro인가요?",
                    "Warm Portrait와 Classic B&W 2종은 영구 무료입니다. 나머지 8종과 커스텀 .cube 3D LUT 가져오기는 Pro(구독 없는 일회성 구매, 모든 다운로드에 7일 무료 체험 포함) 기능입니다.",
                ),
            ],
        },
        # 24. fix-wrong-image-extension-mac
        {
            "path": "/ko/guides/fix-wrong-image-extension-mac/",
            "short": "잘못된 JPG 확장자 · 썸네일 복구",
            "title": "Mac Finder 썸네일 안 뜨는 잘못된 JPG 확장자 복구",
            "title_suffix": False,
            "desc": (
                "PNG·WebP가 .jpg로 저장돼 Mac Finder 썸네일이 안 뜨고 Photoshop 오류가 날 때 무료 헤더 스캔으로 일괄 복구하는 방법을 안내합니다."
            ),
            "summary": ".jpg로 잘못 저장된 PNG/WebP를 무료 감지·복구해 Mac Finder 썸네일 되살리기",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>AI 이미지 생성기나 웹사이트에서 저장한 그림은 파일명이 <code>.jpg</code>로 끝나더라도 실제 내부 데이터는 <code>PNG</code>나 <code>WebP</code>인 경우가 많습니다. "
                "이런 파일은 macOS Finder에서 이미지 미리보기가 뜨지 않고 일반 JPG 문서 아이콘만 표시되며, "
                "Photoshop에서 열 때도 “알 수 없거나 잘못된 JPEG 마커 유형이 발견되었습니다”라는 오류가 발생합니다.</p>\n"
                "<h2>macOS Finder에서 썸네일이 생성되지 않는 이유</h2>\n"
                "<p>Finder의 썸네일 서비스(<code>QLThumbnailGenerator</code>)는 먼저 파일 확장자를 보고 디코더를 고릅니다. "
                "이름은 <code>.jpg</code>인데 파일 헤더가 PNG(<code>89 50 4E 47</code>) 또는 WebP(<code>RIFF…WEBP</code>) 매직 바이트로 시작하면 "
                "macOS가 <code>QLThumbnailErrorDomain error 0</code> 오류를 내고 기본 앱의 일반 JPG 아이콘으로 되돌아가 버립니다.</p>\n"
                "<h2>Flipic Lens에서 단일 사진 또는 폴더 전체 무료 복구</h2>\n"
                '<p>1.0.63 버전부터 <a href="/ko/">Flipic Lens</a>에는 무료 확장자 불일치 감지 및 일괄 복구 기능이 내장되어 있습니다. '
                "파일 헤더의 첫 32바이트만 검사하므로 수백 장을 몇 밀리초 만에 스캔하며 카메라 RAW와 동영상 파일은 안전하게 건너뜁니다.</p>\n"
                "<ol>\n"
                "<li><strong>보면서 바로 수정:</strong> 썸네일이 깨진 <code>.jpg</code> 파일을 더블클릭하면 Flipic Lens가 이미지를 정상 표시하면서 상단 배너(및 사진 정보 <kbd>I</kbd>, 우클릭 메뉴)로 불일치를 알려 줍니다. "
                "<strong>.png로 이름 변경</strong>을 누르면 화질 손실 없이 즉시 복구됩니다.</li>\n"
                "<li><strong>폴더 전체 일괄 복구:</strong> 배너의 <strong>폴더 수정…</strong>을 누르거나 메뉴 막대에서 <strong>도구 › 잘못된 확장자 수정…</strong>(워크벤치에서도 지원)을 선택하면 "
                "폴더 안의 모든 PNG, JPEG, WebP, GIF, HEIC, AVIF, TIFF 확장자 불일치 파일을 한눈에 나열합니다.</li>\n"
                "<li><strong>무손실 이름 변경 또는 진짜 JPEG 변환 선택:</strong>\n"
                "<ul>\n"
                "<li><strong>실제 확장자로 이름 변경(권장, 무손실):</strong> 재인코딩 없이 확장자(<code>.jpg → .png</code>)만 안전하게 고치며 이름 충돌 방지와 <code>.xmp</code> / <code>.MOV</code> 동반 파일 동기화까지 처리합니다. Finder 썸네일이 즉시 살아납니다.</li>\n"
                "<li><strong>진짜 JPEG로 변환(<code>.jpg</code> 파일명 유지):</strong> JPG만 업로드할 수 있는 곳에 제출해야 한다면 투명 PNG 배경을 흰색으로 자동 채우면서 표준 JPEG(화질 92%)로 재인코딩하고 EXIF와 Finder 태그도 그대로 유지합니다.</li>\n"
                "</ul></li>\n"
                "</ol>\n"
                '<p>정상적인 HEIC 폴더를 JPG로 일괄 변환하는 방법은 <a href="/ko/guides/batch-convert-heic-to-jpg-mac/">Mac에서 HEIC → JPG 일괄 변환하기</a> 가이드를 참고하세요.</p>'
            ),
            "howto": [
                "Mac용 Flipic Lens에서 JPG 썸네일이 안 보이는 폴더를 열거나 문제 파일 한 장을 더블클릭합니다.",
                "단일 파일은 상단 배너의 '.png로 이름 변경'을 누르고, 폴더 전체는 '도구 › 잘못된 확장자 수정…'을 선택합니다.",
                "'실제 확장자로 이름 변경(무손실)' 또는 '진짜 JPEG로 변환(.jpg 유지)' 중 원하는 방식을 고릅니다.",
                "'선택 항목 수정'을 누르면 macOS Finder에서 모든 사진의 썸네일이 즉시 정상 표시됩니다.",
            ],
            "faq": [
                (
                    "깨진 JPG 파일에 사진 미리보기 대신 뷰어 앱 아이콘이 뜨는 이유는 무엇인가요?",
                    "macOS QuickLook이 썸네일 디코딩에 실패하면 .jpg 기본 앱으로 지정된 프로그램의 일반 문서 아이콘을 대신 보여 줍니다. 실제 확장자로 고치거나 진짜 JPEG로 변환하면 미리보기가 즉시 복구됩니다.",
                ),
                (
                    ".jpg를 .png로 이름 변경하면 화질이 떨어지나요?",
                    "전혀 떨어지지 않습니다. 내부 픽셀 데이터가 이미 PNG 형식이므로 재압축 없이 잘못 붙은 확장자만 바로잡습니다.",
                ),
                (
                    "일괄 스캔이 카메라 RAW(ARW, CR3, NEF, DNG) 파일을 건드릴 수도 있나요?",
                    "아니요. 모든 카메라 RAW 포맷과 동영상 파일은 확장자 불일치 검사에서 명확히 제외됩니다.",
                ),
                (
                    "잘못된 확장자 수정 기능은 무료인가요?",
                    "네. Flipic Lens 오픈소스 코어에 포함된 완전 무료 기능입니다.",
                ),
            ],
        },
        # 30. view-exif-data-photo-info-mac
        {
            "path": "/ko/guides/view-exif-data-photo-info-mac/",
            "short": "Mac 사진 EXIF 정보 보기",
            "title": "Mac 사진 EXIF·메타데이터 보기 및 위치정보 제거",
            "title_suffix": False,
            "desc": (
                "무료 오프라인 Mac EXIF 뷰어. I 키로 카메라·렌즈·ISO·촬영일·GPS 지도를 확인하고, "
                "⌘I로 셔터카운트·시리얼 검색 및 내보내기 시 EXIF·GPS 제거까지 지원."
            ),
            "summary": "I 키로 EXIF·메타데이터·위치정보 확인, ⌘I 셔터카운트 검색, 공유 전 GPS·EXIF 제거",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>어떤 카메라와 렌즈로 찍은 사진인지 확인하거나, 촬영 날짜와 GPS 위치, 셔터 카운트를 점검하고, "
                "온라인 공유 전에 민감한 메타데이터를 지우려고 40MB 원본을 외부 웹사이트에 올릴 필요는 없습니다.</p>\n"
                '<p><strong><a href="/ko/">Flipic Lens</a></strong>는 Mac에서 100% 오프라인으로 동작하는 2단계 EXIF 뷰어를 제공합니다. '
                "<strong><kbd>I</kbd> 키(무료)</strong>를 누르면 폴더를 넘기는 동안 실시간으로 갱신되는 깔끔한 사이드바에서 촬영 정보를 바로 확인하고, "
                "<strong><kbd>⌘I</kbd>(Pro)</strong>를 누르면 모든 원시 태그·일련번호·MakerNotes까지 직접 검색할 수 있습니다.</p>\n"
                "<h2>1. 무료 EXIF · IPTC · GPS 뷰어 (I 키)</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif.webp" alt="카메라 모델, 렌즈, 셔터 속도, 조리개, ISO, 촬영 날짜, IPTC 캡션, 색상 프로파일을 표시하는 Flipic Lens 사진 정보 사이드바" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>I 키를 눌러 사진을 가리지 않고 옆에 정보 패널을 고정하세요. ⇧I 키로 핵심 정보와 전체 항목 사이를 전환합니다.</figcaption></figure>\n"
                "<ul>\n"
                "<li><strong>탐색 중 실시간 갱신:</strong> 패널을 열어 둔 채 <kbd>←</kbd> <kbd>→</kbd> 키로 사진을 넘기면 셔터 속도, 조리개, ISO, 초점거리, 해상도, 색공간, 파일 크기가 즉시 바뀝니다.</li>\n"
                "<li><strong>IPTC 캡션 확인 및 번역:</strong> 제목, 설명, 촬영자, 저작권, 키워드가 상단에 모여 있어 쉽게 복사할 수 있으며, macOS 15+에서는 온디바이스 번역을 지원합니다.</li>\n"
                "<li><strong>요청 시에만 불러오는 GPS 지도:</strong> 위치 정보가 있는 사진은 <em>지도 보기</em>를 클릭할 때만 작은 지도를 불러와 개인정보를 보호하며 탐색 속도도 유지합니다(중국 본토 좌표 오차 자동 보정).</li>\n"
                "</ul>\n"
                "<h2>Finder 정보 가져오기 vs 미리보기 vs Flipic Lens</h2>\n"
                "<table><thead><tr><th>메타데이터 작업</th><th>Finder / 미리보기</th><th>Flipic Lens 무료 (I)</th><th>Flipic Lens Pro (⌘I)</th></tr></thead><tbody>\n"
                "<tr><td>해상도, 형식, 용량, 날짜</td><td>기본 정보</td><td>전체 표시, 넘길 때 실시간 갱신</td><td>전체 표시 및 검색</td></tr>\n"
                "<tr><td>카메라, 렌즈, 노출, ISO, 색프로파일</td><td>미리보기 인스펙터</td><td>한눈에 보는 사이드바 (⇧I 전체)</td><td>6개 분류 + 원시 태그 검색</td></tr>\n"
                "<tr><td>IPTC 캡션, 키워드 및 번역</td><td>번역 미지원</td><td>복사 + 온디바이스 번역</td><td>전체 보기 및 복사</td></tr>\n"
                "<tr><td>셔터 카운트 및 바디/렌즈 시리얼</td><td>대부분 숨김</td><td>—</td><td>MakerNotes 검색 + 사이드바 고정</td></tr>\n"
                "<tr><td>내보낼 때 GPS · 시리얼 제거</td><td>추가 작업 필요</td><td>원클릭 체크박스 (⌘S)</td><td>포함</td></tr>\n"
                "<tr><td>오프라인 저작권 증빙 (PDF / PNG)</td><td>미지원</td><td>—</td><td>연속 인접 컷 + SHA-256 해시</td></tr>\n"
                "</tbody></table>\n"
                "<h2>2. 셔터 카운트와 시리얼 번호 오프라인 검색 (⌘I, Pro)</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-exif-en.webp" alt="NIKON Z 8 바디 일련번호, 셔터 카운트 42,857회, 렌즈 일련번호를 사이드바에 고정한 Flipic Lens Pro EXIF 검사기 화면" width="1680" height="1338" loading="lazy" decoding="async">'
                "<figcaption>⌘I를 눌러 원하는 항목이나 영문 원시 EXIF 태그(shutter, serial, AF, ISO)를 검색하고 핀 아이콘으로 일상 사이드바에 고정하세요.</figcaption></figure>\n"
                "<p>동일한 카메라 바디 두 대를 함께 쓰거나 중고 바디·렌즈를 확인할 때는 <strong>Pro EXIF 검사기(<kbd>⌘I</kbd>)</strong>로 MakerNotes를 직접 검색하고 "
                "바디 일련번호, 렌즈 일련번호, 셔터 카운트를 평소 사이드바에 고정해 두세요. 자세한 내용은 "
                '<a href="/ko/guides/check-shutter-count-serial-copyright-proof-mac/">셔터 카운트·시리얼 및 저작권 증명서 가이드</a>에서 확인할 수 있습니다.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}copyright-proof-en.webp" alt="전체 증빙 모드와 마스킹 모드, 연속 인접 컷 증거 및 SHA-256 해시를 제공하는 Flipic Lens 원본 저작권 증명서 생성 화면" width="1920" height="1458" loading="lazy" decoding="async">'
                "<figcaption>⌘I에서 곧바로 오프라인 원본 저작권·메타데이터 증명서(PDF/PNG)를 생성하세요. 이의 제기용 전체 모드와 공개용 마스킹 모드를 모두 지원합니다.</figcaption></figure>\n"
                "<h2>3. EXIF로 깔끔한 포토 프레임 만들기 — 또는 공유 전 제거하기</h2>\n"
                f'<figure><img class="shot" src="{SHOTS}exif-frame-en.webp" alt="산토리니 사진 하단 여백에 카메라 모델, 렌즈, 초점거리, 조리개, 셔터 속도, ISO를 배치한 Flipic Lens EXIF 포토 프레임 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧B 키를 눌러 포트폴리오나 SNS 게시용 카메라·렌즈·노출 정보 프레임을 무료로 자동 생성하세요.</figcaption></figure>\n"
                "<ul>\n"
                '<li><strong>무료 EXIF 포토 프레임 (<kbd>⇧B</kbd>):</strong> 흰색·검정·블러 여백 위에 바디, 렌즈, 초점거리, 조리개, 셔터 속도, ISO를 자동 조판합니다. 자세한 방법은 <a href="/ko/guides/exif-photo-frame-mac/">Mac에서 EXIF 포토 프레임 만들기</a>에서 확인하세요.</li>\n'
                "<li><strong>게시 전 GPS·시리얼 번호 제거 (무료):</strong> <kbd>⌘S</kbd> 내보내기나 <kbd>⇧⌘C</kbd> 일괄 변환에서 나머지 촬영 정보는 유지한 채 GPS 위치 정보나 카메라·렌즈 시리얼 번호만 개별적으로 지울 수 있습니다.</li>\n"
                "</ul>"
            ),
            "howto": [
                "Flipic Lens에서 JPEG, HEIC, PNG, WebP 또는 카메라 RAW 파일을 엽니다.",
                "I 키를 눌러 카메라, 렌즈, 노출, IPTC 캡션, GPS 지도를 확인하고 ⇧I 키로 핵심 정보와 전체 항목을 전환합니다.",
                "⌘I(Pro / 7일 체험)를 눌러 셔터 카운트, 바디·렌즈 일련번호, MakerNotes를 검색해 사이드바에 고정하거나 저작권 증명서 PDF를 내보냅니다.",
                "공개 공유용 사본을 만들 때는 ⌘S 내보내기에서 GPS 제거 또는 시리얼 번호 제거에 체크합니다.",
            ],
            "faq": [
                (
                    "Flipic Lens에서 사진 EXIF 정보 보기는 무료인가요?",
                    "네. 고정형 사진 정보 패널(I / ⇧I), IPTC 읽기 및 번역, 요청 시 GPS 지도, EXIF 포토 프레임(⇧B), 내보내기 시 GPS·시리얼 번호 제거는 모두 무료입니다. 검색 가능한 ⌘I Pro EXIF 검사기(셔터 카운트, 시리얼, 고정 기능)와 오프라인 저작권 증명서 PDF는 7일 체험과 선택형 Pro 업그레이드에 포함됩니다.",
                ),
                (
                    "EXIF 메타데이터를 읽을 때 사진이 외부로 업로드되나요?",
                    "전혀 업로드되지 않습니다. 모든 EXIF, IPTC, MakerNotes, SHA-256 계산은 Mac 내부에서 100% 오프라인으로 처리됩니다. 선택형 지도는 '지도 보기'를 클릭할 때만 불러옵니다.",
                ),
                (
                    "일부 사진에 셔터 카운트나 렌즈 일련번호가 없는 이유는 무엇인가요?",
                    "원본 그대로의 카메라 파일(JPG 또는 RAW)에만 셔터 카운트와 일련번호가 담긴 제조사 MakerNotes가 유지됩니다. SNS나 메신저에 올린 파일은 대개 업로드 과정에서 이 태그가 제거됩니다.",
                ),
            ],
        },
        # 31. combine-photos-side-by-side-vertical-mac
        {
            "path": "/ko/guides/combine-photos-side-by-side-vertical-mac/",
            "short": "Mac 사진 합치기 · 세로/가로 이어붙이기",
            "title": "Mac 사진 합치기: 나란히·세로 길게·2×2 무료 콜라주",
            "title_suffix": False,
            "desc": "Flipic Lens 콜라주 스튜디오로 Mac에서 두 장 나란히 비교, 세로 길게 이어붙이기, 2×2·9분할 격자를 무료 오프라인 제작.",
            "summary": "가로·세로 길게 이어붙이기, 2×2·9분할 격자, 고화질 JPG/PNG 오프라인 저장",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>전후 비교를 위해 사진 두 장을 나란히 붙이거나, 여러 장의 풍경·스크린샷을 세로로 길게 이어 붙이거나, "
                "깔끔한 4분할 격자를 만들려고 개인 사진을 광고 많은 웹사이트에 올리거나 포토샵을 켤 필요는 없습니다.</p>\n"
                '<p><strong><a href="/ko/">Flipic Lens</a></strong>에는 <strong>콜라주 스튜디오</strong>(도구 › 콜라주 스튜디오)가 기본 내장되어 있습니다. '
                "표준 격자와 가로·세로 긴 사진 이어붙이기는 완전 무료이며, Mac 내부에서 원본 인쇄 화질로 로컬 렌더링됩니다.</p>\n"
                '<div class="collage-samples">'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-editorial.webp" alt="한지 질감 배경 · 메인 1장 + 서브 3장 자유 배치 앨범" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>한지 질감 · 메인 1 + 서브 3 (자유 캔버스)</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-grid.webp" alt="린넨 배경 · 균등 간격 2×2 격자와 얇은 검은 테두리" width="1600" height="1200" loading="lazy" decoding="async"><figcaption>린넨 배경 · 2×2 격자 검은 테두리</figcaption></figure>'
                f'<figure><img class="shot" src="{SHOTS}collage-sample-strip.webp" alt="다크룸 블랙 배경 · 가로 3장 연결 스트립" width="1600" height="920" loading="lazy" decoding="async"><figcaption>다크룸 블랙 · 가로 3장 스트립 (무료)</figcaption></figure>'
                "</div>\n"
                "<h2>Mac에서 오프라인으로 사진을 합치는 3가지 방법</h2>\n"
                "<table><thead><tr><th>원하는 레이아웃</th><th>모드</th><th>조절 항목</th><th>무료 / Pro</th></tr></thead><tbody>\n"
                "<tr><td>가로 나란히 / 3연작 비교</td><td>긴 스트립 (가로)</td><td>여백, 픽셀 간격, 가는 테두리 및 모서리 반경</td><td>무료</td></tr>\n"
                "<tr><td>세로 길게 이어붙이기 / 스크롤 스토리</td><td>긴 스트립 (세로)</td><td>자동 폭 정렬, 고해상도 원본 내보내기</td><td>무료</td></tr>\n"
                "<tr><td>2×2·9분할 격자 또는 앨범형 편집 배치</td><td>템플릿 격자 / 자유 캔버스</td><td>종이 질감 배경, 메인 1장 + 서브 3장, 개별 2×2 그룹</td><td>격자 무료 · 자유 캔버스 Pro</td></tr>\n"
                "</tbody></table>\n"
                f'<figure><img class="shot" src="{SHOTS}collage-studio-en.webp" alt="종이 질감 배경, 편집 가능한 2×2 그룹, 간격·테두리·모서리 반경 조절 기능을 갖춘 Flipic Lens 콜라주 스튜디오 화면" width="1600" height="1018" loading="lazy" decoding="async">'
                "<figcaption>도구 › 콜라주 스튜디오에서 모든 변경이 실시간으로 반영되며, 작업 중인 레이아웃은 '최근 콜라주'에 로컬 자동 저장됩니다.</figcaption></figure>\n"
                "<h2>3단계로 사진 합치기</h2>\n"
                "<ol>\n"
                "<li>Flipic Lens 뷰어나 워크벤치에서 합칠 사진을 선택합니다(<kbd>⌘</kbd> 클릭 또는 <kbd>⌘A</kbd>).</li>\n"
                "<li>메뉴에서 <strong>도구 › 콜라주 스튜디오</strong>를 엽니다.</li>\n"
                "<li>가로·세로 이어붙이기는 <strong>긴 스트립</strong>, 4·9분할 격자는 <strong>템플릿 격자</strong>, 종이 배경 위에 자유 배치하거나 부분 격자를 섞으려면 <strong>자유 캔버스</strong>(Pro / 7일 체험)를 고른 뒤 고화질 JPG 또는 투명 PNG로 내보냅니다.</li>\n"
                "</ol>\n"
                '<p>전체 기능은 <a href="/ko/guides/mac-photo-collage-maker-grid-freeform/">Mac 사진 콜라주 스튜디오 가이드</a>에서 자세히 확인하세요. '
                '한 페이지에 여러 장을 모아 인쇄하거나 PDF 컨택트 시트를 만들려면 <a href="/ko/guides/print-multiple-photos-one-page-contact-sheet-mac/">다중 사진 인쇄 및 PDF 컨택트 시트 (⌘P)</a>를 참고하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 합칠 사진 두 장 이상을 선택합니다.",
                "도구 › 콜라주 스튜디오를 열고 긴 스트립, 템플릿 격자 또는 자유 캔버스를 선택합니다.",
                "간격, 테두리, 모서리 반경을 조절한 뒤 고해상도 JPG 또는 PNG로 내보냅니다.",
            ],
            "faq": [
                (
                    "Mac에서 사진을 긴 스트립이나 격자로 합치는 것은 무료인가요?",
                    "네. Flipic Lens의 템플릿 격자와 가로·세로 긴 스트립 이어붙이기는 워터마크나 해상도 제한 없이 완전 무료입니다.",
                ),
                (
                    "콜라주 스튜디오에서 사진이 외부 서버로 업로드되나요?",
                    "전혀 업로드되지 않습니다. 모든 배치와 내보내기는 Mac 내부에서 100% 로컬로 처리됩니다.",
                ),
            ],
        },
        # 32. batch-resize-compress-images-mac
        {
            "path": "/ko/guides/batch-resize-compress-images-mac/",
            "short": "Mac 이미지 일괄 크기 조정·압축",
            "title": "Mac 이미지 일괄 크기 조정·압축·변환 (무료·오프라인)",
            "title_suffix": False,
            "desc": "⇧⌘C로 긴 변 크기 조정, 최대 MB 용량 제한, sRGB 변환, GPS·시리얼 제거, 워터마크 적용까지 Mac 오프라인 일괄 처리.",
            "summary": "긴 변 리사이즈, MB 용량 제한, sRGB 변환, 워터마크 및 GPS 제거",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>1~2 MB 용량 제한이 있는 웹사이트 제출, 클라이언트가 요청한 1600 px sRGB 사본, 게시 전 워터마크와 GPS 제거까지—"
                "미리보기에서 한 장씩 처리하면 시간이 너무 오래 걸리고, 온라인 압축 사이트는 개인 파일을 업로드해야 합니다.</p>\n"
                '<p><strong><a href="/ko/">Flipic Lens</a></strong>에서 <kbd>⇧⌘C</kbd>를 누르면 무료 오프라인 '
                "<strong>일괄 변환 및 크기 조정</strong> 창이 열려 원본을 전혀 건드리지 않고 폴더 전체를 한 번에 처리할 수 있습니다.</p>\n"
                f'<figure><img class="shot" src="{SHOTS}convert.webp" alt="형식 선택, 화질 슬라이더, 출력 폴더 옵션을 표시하는 Flipic Lens 일괄 변환 창" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>⇧⌘C는 크기 조정 및 변환된 사본을 별도 폴더에 저장하며 실시간 진행률 표시와 취소/Esc 중단을 지원합니다.</figcaption></figure>\n"
                "<h2>한 번의 오프라인 일괄 작업으로 가능한 기능 (무료)</h2>\n"
                "<ul>\n"
                "<li><strong>긴 변 기준 크기 조정:</strong> 긴 변을 1080, 1600, 2048 px 또는 원하는 픽셀 한도로 일괄 맞춥니다.</li>\n"
                "<li><strong>최대 파일 용량(MB) 제한:</strong> 내보내는 모든 사진이 지정한 MB 이하로 들어가도록 자동 압축합니다.</li>\n"
                "<li><strong>포맷 변환 및 sRGB 변환:</strong> JPEG, PNG, HEIC 간 변환과 함께 웹 색감이 일관되게 보이도록 sRGB 변환을 지원합니다.</li>\n"
                "<li><strong>개인정보 메타데이터 제거:</strong> 노출 정보는 유지한 채 GPS 위치 정보와 카메라·렌즈 시리얼 번호만 개별적으로 제거할 수 있습니다.</li>\n"
                "<li><strong>워터마크 및 EXIF 프레임:</strong> 저장해 둔 텍스트·로고 워터마크(<code>{index}</code> 번호 자동 삽입 포함)나 깔끔한 EXIF 테두리를 전체 배치에 한꺼번에 입힙니다.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}wm-editor-en.webp" alt="기울기와 불투명도 슬라이더가 있는 타일형 텍스트 워터마크 미리보기를 보여 주는 Flipic Lens 워터마크 편집기" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>원본을 수정하지 않고 재사용 가능한 텍스트나 로고 워터마크를 원하는 사진 묶음에 일괄 적용하세요.</figcaption></figure>\n"
                '<p>아이폰 사진 포맷만 바꾸고 싶다면 <a href="/ko/guides/batch-convert-heic-to-jpg-mac/">Mac에서 HEIC를 JPG로 일괄 변환하는 4가지 방법</a>을, '
                '촬영 정보를 하단 여백에 넣고 싶다면 <a href="/ko/guides/exif-photo-frame-mac/">EXIF 포토 프레임 (⇧B)</a> 가이드를 확인하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 폴더를 열거나 변환할 사진 일부를 선택합니다.",
                "⇧⌘C를 눌러 일괄 변환 창을 열고 JPEG/PNG/HEIC, 긴 변 픽셀 또는 최대 MB 용량을 설정합니다.",
                "필요에 따라 sRGB, GPS·시리얼 제거, 워터마크를 켠 뒤 출력 폴더를 지정해 실행합니다.",
            ],
            "faq": [
                (
                    "일괄 크기 조정을 실행하면 원본 사진이 덮어쓰기되나요?",
                    "절대 덮어쓰지 않습니다. Flipic Lens는 항상 별도의 대상 폴더나 하위 폴더에 결과를 저장하며, 같은 이름의 원본을 보호하고 작업 도중 취소/Esc 중단을 지원합니다.",
                ),
                (
                    "사진을 한 장당 1.5 MB나 2 MB 이하로 맞출 수 있나요?",
                    "네. 내보내기(⌘S)와 일괄 변환(⇧⌘C) 모두에서 목표 최대 파일 크기(MB)를 직접 지정할 수 있습니다.",
                ),
            ],
        },
        # 33. copy-text-from-image-mac-offline
        {
            "path": "/ko/guides/copy-text-from-image-mac-offline/",
            "short": "Mac 이미지 텍스트 복사 (오프라인 OCR)",
            "title": "Mac 이미지 텍스트 복사: 오프라인 OCR과 표 변환",
            "title_suffix": False,
            "desc": "업로드 없이 Mac에서 스크린샷·문서·사진 속 글자를 즉시 복사. 무료 오프라인 OCR과 ~13MB 표 인식 모델로 Excel 붙여넣기.",
            "summary": "열자마자 무료 오프라인 OCR, Excel 표 붙여넣기, Pro ⌘F 텍스트 검색",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>스크린샷, 영수증, 포스터, 인쇄된 표에서 글자를 복사하려고 민감한 문서를 온라인 OCR 사이트에 올릴 필요는 없습니다. "
                '<strong><a href="/ko/">Flipic Lens</a></strong>는 이미지를 여는 즉시 완전 무료로 오프라인 텍스트 인식을 실행해 기다릴 필요가 없습니다.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}browse-01.webp" alt="폴더 탐색 중 즉시 오프라인 텍스트 선택이 준비된 Flipic Lens 이미지 뷰어 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>사진이나 스크린샷을 열고 바로 마우스로 글자를 드래그해 복사하거나, 우클릭 › 이미지의 모든 텍스트 복사를 선택하세요.</figcaption></figure>\n"
                "<h2>Flipic Lens OCR이 간편한 이유</h2>\n"
                "<ul>\n"
                "<li><strong>열자마자 즉시 인식 + 인접 사진 사전 스캔:</strong> 방향키로 폴더를 넘기는 동안 이전·다음 사진도 백그라운드에서 미리 인식해 둡니다.</li>\n"
                "<li><strong>선택형 ~13 MB 온디바이스 고정밀 모델:</strong> <em>설정 › 보기 › 텍스트</em>에서 한 번만 내려받으면(PP-OCRv6 Small, Apache-2.0) 스크린샷·문서·영수증 인식률이 크게 올라가며, <strong>표는 셀 구조를 유지한 채 Excel이나 Numbers에 바로 붙여넣을 수 있습니다</strong>.</li>\n"
                "<li><strong>100% 비공개 · 오프라인 처리:</strong> 계약서, 신분증, 코드 스크린샷이 Mac 밖으로 나가지 않습니다.</li>\n"
                "<li><strong>폴더 전체 텍스트 검색 (Pro):</strong> <kbd>⌘F</kbd>를 눌러 '영수증', 'WiFi' 같은 단어를 입력하면 해당 글자가 들어 있는 사진만 즉시 추려냅니다.</li>\n"
                "</ul>\n"
                f'<figure><img class="shot" src="{SHOTS}pro-text-en.webp" alt="폴더에서 invoice 단어가 포함된 사진만 필터링한 Flipic Lens 텍스트 검색 화면" width="1440" height="900" loading="lazy" decoding="async">'
                "<figcaption>열려 있는 사진의 텍스트 복사는 무료이며, Pro는 ⌘F 폴더 전체 텍스트 검색을 추가로 제공합니다.</figcaption></figure>\n"
                '<p>이미지 안에 저장된 메타데이터 캡션을 읽고 싶다면 <a href="/ko/guides/read-iptc-caption-mac/">Mac에서 IPTC 캡션 읽기 가이드</a>를 확인하세요.</p>'
            ),
            "howto": [
                "Flipic Lens에서 스크린샷, 문서 사진 또는 이미지를 엽니다.",
                "이미지 위의 글자를 바로 드래그해 선택하거나 우클릭 › 이미지의 모든 텍스트 복사를 누릅니다.",
                "선택 사항: 설정 › 보기 › 텍스트에서 ~13 MB 온디바이스 모델을 받으면 인식률 향상과 Excel·Numbers 표 붙여넣기를 사용할 수 있습니다.",
            ],
            "faq": [
                (
                    "Flipic Lens의 이미지 텍스트 복사는 무료이고 오프라인인가요?",
                    "네. 기본 텍스트 인식과 선택형 ~13 MB 고정밀 모델 모두 Mac 내부에서 100% 오프라인·무료로 동작하며 어떤 파일도 업로드하지 않습니다.",
                ),
                (
                    "인식한 표를 Excel이나 Numbers에 바로 붙여넣을 수 있나요?",
                    "네. 설정 › 보기 › 텍스트에서 선택형 ~13 MB 모델을 내려받으면 복사한 표가 행과 열을 유지한 채 Excel이나 Numbers에 붙여넣기됩니다.",
                ),
            ],
        },
        # 34. mac-photo-viewer-like-windows
        {
            "path": "/ko/guides/mac-photo-viewer-like-windows/",
            "short": "윈도우 사진 뷰어 맥 대체",
            "title": "윈도우 사진 뷰어 맥 대체: 방향키·휠 확대 무료 뷰어",
            "title_suffix": False,
            "desc": "꿀뷰·윈도우 사진 뷰어 맥 대체 무료 앱. 사진 한 장 열고 방향키 다음 사진, 마우스 휠 확대, 0 키 100% 초점, I EXIF, ⌘⌫ 삭제까지.",
            "summary": "더블클릭 → 방향키 다음 사진 → 마우스 휠 확대 → ⌘⌫ 삭제까지 맥에서 그대로",
            "published": UPDATED,
            "updated": UPDATED,
            "body": (
                "<p>윈도우에서 맥으로 넘어오면 가장 먼저 어색해지는 것이 사진 보기입니다. 윈도우 사진 뷰어나 꿀뷰(Honeyview)처럼 "
                "폴더 안의 사진 한 장만 더블클릭하고 방향키(<kbd>←</kbd> <kbd>→</kbd>)로 다음 사진을 넘기며, 마우스 휠로 확대하고 "
                "마음에 안 드는 사진은 바로 지우고 싶은데 macOS 기본 앱은 흐름이 다릅니다. "
                f'무료 오픈소스 네이티브 Mac 앱 <strong><a href="/ko/">Flipic Lens</a></strong>(약 {SIZE})는 바로 이 익숙한 탐색 루프를 맥에 그대로 구현합니다.</p>\n'
                f'<figure><img class="shot" src="{SHOTS}demo-paging.webp" alt="34개 카메라의 RAW 파일 34장을 방향키로 즉시 넘기는 Flipic Lens 화면" width="960" height="540" loading="lazy" decoding="async">'
                "<figcaption>가져오기 없이 사진 한 장을 열고 방향키(→)로 폴더 안의 모든 사진을 바로 넘기는 실제 화면.</figcaption></figure>\n"
                "<h2>macOS 기본 앱이 윈도우 사진 뷰어와 다른 이유</h2>\n"
                "<table><thead><tr><th>기능</th><th>미리보기(Preview)</th><th>훑어보기(Quick Look)</th><th>Flipic Lens (무료)</th></tr></thead><tbody>\n"
                "<tr><td>한 장 더블클릭 후 폴더 탐색</td><td>불가 (파일 1개만 열림)</td><td>Finder 선택 범위만</td><td>가능 (폴더 전체)</td></tr>\n"
                "<tr><td>방향키 다음 사진</td><td><kbd>⌘A</kbd> + <kbd>⌘↓</kbd> 후 가능</td><td><kbd>←</kbd> <kbd>→</kbd> (선택된 파일)</td><td><kbd>←</kbd> <kbd>→</kbd> 즉시 이동</td></tr>\n"
                "<tr><td>마우스 휠 확대</td><td>스크롤로 동작</td><td><kbd>⌘+</kbd> / <kbd>⌘-</kbd> 단축키</td><td>포인터 기준 휠/핀치 확대</td></tr>\n"
                "<tr><td>100% 초점 확인</td><td>별도 확대 필요</td><td>미지원</td><td><kbd>0</kbd> 키 누르는 동안 100%</td></tr>\n"
                "<tr><td>사진 정보(EXIF)</td><td><kbd>⌘I</kbd> 인스펙터 창</td><td>미지원</td><td><kbd>I</kbd> 키로 즉시 확인</td></tr>\n"
                "<tr><td>삭제 및 복구</td><td>메뉴에서 휴지통 이동</td><td>제한적</td><td><kbd>⌘⌫</kbd> 휴지통 / <kbd>⌘Z</kbd> 복구</td></tr>\n"
                "</tbody></table>\n"
                "<ul>\n"
                "<li><strong>미리보기(Preview):</strong> Apple은 미리보기를 문서·마크업 도구로 설계했습니다. 사진 한 장을 더블클릭하면 그 파일만 열리기 때문에 방향키를 눌러도 다음 사진으로 넘어가지 않습니다. 전체 선택 후 한 창에 여는 방법은 <a href=\"/ko/guides/mac-preview-next-image/\">맥 미리보기에서 다음 사진 넘기는 3가지 방법</a>을 참고하세요.</li>\n"
                "<li><strong>훑어보기(Quick Look):</strong> <kbd>Space</kbd>로 빠르게 띄워 방향키로 이동할 수 있지만, Finder에서 선택한 범위에만 묶여 있고 마우스 휠 확대나 필름스트립·별점·EXIF 패널이 없습니다.</li>\n"
                "</ul>\n"
                "<h2>Flipic Lens로 윈도우 사진 뷰어·꿀뷰 흐름 그대로 쓰기</h2>\n"
                "<p>Flipic Lens는 사진 보관함으로 가져올 필요 없이 Finder의 폴더를 직접 읽습니다. 꿀뷰 맥 대체 앱이나 가벼운 윈도우 사진 뷰어 대안을 찾을 때 필요한 핵심 조작이 모두 기본 단축키로 준비되어 있습니다.</p>\n"
                "<ol>\n"
                "<li><strong>폴더 안의 사진 한 장 열기:</strong> Finder에서 JPEG, HEIC, PNG, WebP 또는 카메라 RAW 파일 아무거나 한 장을 더블클릭하거나 <strong>다음으로 열기 › Flipic Lens</strong>로 엽니다.</li>\n"
                "<li><strong>방향키 다음 사진 탐색:</strong> <kbd>→</kbd>로 다음 사진, <kbd>←</kbd>로 이전 사진으로 즉시 넘어갑니다. 맥북 트랙패드에서는 두 손가락 스와이프로 넘길 수 있고, 하단 필름스트립으로 폴더 전체를 한눈에 훑을 수 있습니다.</li>\n"
                "<li><strong>마우스 휠 확대 &amp; 100% 초점 점검:</strong> 마우스 휠이나 트랙패드 핀치로 커서 위치를 중심으로 부드럽게 확대·축소합니다. <kbd>0</kbd> 키를 누르고 있으면 포인터 위치가 즉시 100% 원본 크기로 열리고, 손을 떼면 창 맞춤 보기로 돌아옵니다.</li>\n"
                "<li><strong>EXIF 정보 확인 &amp; 별점 셀렉:</strong> <kbd>I</kbd> 키를 누르면 조리개, 셔터 속도, ISO, 렌즈 등 EXIF 메타데이터가 바로 열립니다. 마음에 드는 사진은 <kbd>1</kbd>–<kbd>5</kbd>로 별점을 매기거나 <kbd>P</kbd>로 채택 표시를 남길 수 있으며, Lightroom이 그대로 읽는 표준 XMP 형식으로 저장됩니다.</li>\n"
                "<li><strong>빠른 삭제 및 실행 취소:</strong> 흔들리거나 잘못 찍힌 사진은 <kbd>⌘⌫</kbd> 한 번으로 휴지통에 보내고, 실수로 지웠다면 <kbd>⌘Z</kbd>로 즉시 되돌립니다.</li>\n"
                "</ol>\n"
                "<h2>Mac 기본 사진 뷰어로 설정하기 (⌘I)</h2>\n"
                "<p>앞으로 더블클릭만으로 Flipic Lens가 바로 열리도록 파일 형식별 기본 앱을 지정하세요. 이미지 변환이나 꿀뷰·IrfanView 같은 부가 기능 비교가 궁금하다면 <a href=\"/ko/guides/irfanview-for-mac/\">맥용 IrfanView · 꿀뷰 무료 대안 가이드</a>도 함께 읽어 보세요.</p>\n"
                "<ol>\n"
                "<li>Finder에서 JPEG 같은 이미지 파일 하나를 선택하고 <kbd>⌘I</kbd>(정보 가져오기)를 누릅니다.</li>\n"
                "<li><strong>다음으로 열기</strong> 항목을 펼쳐 <strong>Flipic Lens</strong>를 선택합니다.</li>\n"
                "<li>바로 아래 <strong>모두 변경…</strong> 버튼을 클릭하면 같은 확장자의 모든 파일이 Flipic Lens로 열립니다.</li>\n"
                "<li>HEIC, PNG, WebP, CR3, ARW 등 자주 쓰는 다른 형식도 같은 방식으로 한 번씩 지정하거나, Flipic Lens의 <strong>설정(<kbd>⌘,</kbd>) › 일반 › 기본 뷰어로 설정</strong>을 눌러 한꺼번에 연결합니다.</li>\n"
                "</ol>\n"
                "<h2>윈도우에서 넘어온 사용자가 자주 쓰는 추가 단축키</h2>\n"
                "<ul>\n"
                "<li><strong><kbd>Esc</kbd> 또는 <kbd>⌘W</kbd>:</strong> 설정에서 활성화하면 <kbd>Esc</kbd> 한 번으로 뷰어 창을 닫고 바로 Finder로 돌아옵니다.</li>\n"
                "<li><strong><kbd>Space</kbd>:</strong> 전체 화면 또는 확대 확인을 빠르게 전환해 디테일을 점검합니다.</li>\n"
                "<li><strong><kbd>⌘E</kbd>:</strong> 설정해 둔 Lightroom, Photoshop, Capture One으로 현재 사진(JPG 옆의 RAW 우선)을 바로 보냅니다.</li>\n"
                "<li><strong>외장하드·exFAT 대용량 폴더 지원:</strong> 수천~수만 장의 사진 폴더도 카탈로그 가져오기 없이 가볍게 탐색합니다.</li>\n"
                "</ul>"
            ),
            "howto": [
                "Finder에서 사진 파일 하나를 선택해 ⌘I › 다음으로 열기에서 Flipic Lens를 고르고 '모두 변경…'을 클릭해 기본 뷰어로 설정합니다.",
                "폴더 안의 사진 한 장을 더블클릭해 Flipic Lens로 열고, ← → 방향키로 폴더 전체를 넘깁니다.",
                "마우스 휠이나 핀치로 확대하고, 0 키를 누른 채 포인터 위치의 100% 초점을 확인한 뒤 I 키로 EXIF 정보를 봅니다.",
                "탈락 사진은 ⌘⌫로 휴지통에 보내고, 실수했다면 ⌘Z로 바로 복구합니다.",
            ],
            "faq": [
                (
                    "윈도우 사진 뷰어나 꿀뷰 같은 무료 맥 사진 뷰어가 있나요?",
                    "네. Flipic Lens는 무료 오픈소스 네이티브 Mac 앱으로, 사진 한 장만 더블클릭하면 폴더 전체를 ← → 방향키로 넘기고 마우스 휠 확대, EXIF 확인, ⌘⌫ 삭제까지 윈도우 사진 뷰어와 같은 흐름으로 쓸 수 있습니다.",
                ),
                (
                    "맥에서 마우스 휠 확대와 100% 초점 확인은 어떻게 하나요?",
                    "Flipic Lens에서 마우스 휠이나 트랙패드 핀치로 커서 위치 기준 확대·축소가 됩니다. 0 키를 누르고 있는 동안 포인터 위치가 100% 원본 크기로 표시되고, 손을 떼면 창 맞춤 화면으로 돌아옵니다.",
                ),
                (
                    "맥 기본 사진 뷰어를 미리보기에서 Flipic Lens로 바꾸는 방법은?",
                    "Finder에서 이미지 파일을 선택하고 ⌘I를 누른 뒤 '다음으로 열기'에서 Flipic Lens를 선택하고 '모두 변경…'을 클릭하세요. 설정(⌘,) › 일반 › 기본 뷰어로 설정에서 여러 형식을 한 번에 지정할 수도 있습니다.",
                ),
                (
                    "⌘⌫로 지운 사진은 바로 영구 삭제되나요?",
                    "아니요. ⌘⌫는 현재 사진을 macOS 휴지통으로만 이동하므로 안전합니다. 실수로 지웠다면 Flipic Lens 안에서 ⌘Z를 눌러 즉시 되돌릴 수 있습니다.",
                ),
            ],
        },
    ]

    return {
        "code": "ko",
        "t_patch": t_patch,
        "guides_hub": guides_hub,
        "changelog": changelog,
        "extra_guides": extra_guides,
    }
