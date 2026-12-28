# -*- coding: utf-8 -*-
"""Korean (ko) and German (de) editions of Wave 2 comparison guides:
- FastStone Image Viewer & ACDSee alternative for Mac (ko + de)
- Lightroom Classic culling & filter companion / alternative (ko + de)
"""

GUIDES_ADD = {
    "ko": [
        {
            "path": "/ko/guides/faststone-acdsee-alternative-mac/",
            "title": "Mac용 FastStone·ACDSee 대체 이미지 뷰어 비교 (2026)",
            "short": "FastStone·ACDSee Mac 대안",
            "desc": "윈도우 FastStone·ACDSee가 그립다면? ACDSee Mac, XnView MP, 무료 오픈소스 Flipic Lens의 방향키 탐색, 26종 RAW, 100% 초점, 일괄 변환을 비교했습니다.",
            "summary": "FastStone, ACDSee for Mac, XnView MP, Flipic Lens를 실제 작업 흐름 기준으로 비교해 맥에서 손에 익은 사진 뷰어를 고를 수 있게 정리했습니다.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>윈도우에서 맥으로 넘어온 사진가와 일반 사용자가 가장 먼저 아쉬워하는 프로그램은 단연 <strong>FastStone Image Viewer</strong>와 <strong>ACDSee</strong>입니다. 사진 한 장을 더블클릭해 열고 방향키로 폴더 전체를 넘기며, 꾹 눌러 100% 초점을 확인하고, EXIF와 히스토그램을 본 뒤 바로 일괄 변환까지 끝내는 단순한 리듬 때문입니다.</p>
<p>아쉽게도 FastStone은 macOS 네이티브 버전이 없고, ACDSee Photo Studio for Mac은 무겁고 비용 부담이 큰 편입니다. 네 가지 도구—FastStone(윈도우 전용), <strong>ACDSee Photo Studio for Mac</strong>, <strong>XnView MP</strong>, 그리고 무료 오픈소스 <strong>Flipic Lens</strong>—를 매일 쓰는 동작 위주로 나란히 비교했습니다.</p>

<h2>FastStone vs ACDSee Mac vs XnView MP vs Flipic Lens</h2>
<table>
<thead><tr><th>비교 항목</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (Mac 네이티브)</th></tr></thead>
<tbody>
<tr><td>macOS 네이티브 지원</td><td>미지원 (윈도우 전용)</td><td>macOS 지원</td><td>크로스 플랫폼 (Qt 기반)</td><td><strong>네이티브 Swift / AppKit (~17 MB, 즉시 실행)</strong></td></tr>
<tr><td>더블클릭 후 방향키 폴더 넘기기</td><td>핵심 강점</td><td>브라우저·관리 화면 중심</td><td>지원, 초기 실행이 다소 느림</td><td><strong>한 장 더블클릭으로 바로 열고 ← →로 폴더 전체 탐색</strong></td></tr>
<tr><td>카메라 RAW 및 외장하드 속도</td><td>주요 RAW 지원</td><td>RAW 지원, 인덱싱이 무거운 편</td><td>포맷 호환 범위가 매우 넓음</td><td><strong>26종 카메라 RAW 가져오기 없이 즉시 열기</strong>, exFAT 외장하드 17만 장도 약 2초 만에 표시</td></tr>
<tr><td>100% 초점 돋보기와 화질 점검</td><td>좌클릭 길게 눌러 100% 확대</td><td>1:1 확대 및 히스토그램 지원</td><td>기본 확대 전환 및 정보 보기</td><td><strong><kbd>0</kbd> 키를 눌러 커서 위치 100% 초점 확인</strong> + 무료 <kbd>H/J/K/A</kbd>(히스토그램·지브라·피킹·AF 측거점)</td></tr>
<tr><td>필터, 콜라주, EXIF 액자</td><td>기본 보정 및 밀착 인화지</td><td>통합 보정 및 DAM 관리</td><td>기본 필터와 간단한 이어 붙이기</td><td><strong>24종 필름 룩(8종 무료 + 블랙미스트/비네팅)</strong>, 콜라주 스튜디오, 무료 EXIF 사진 액자</td></tr>
<tr><td>가격 및 라이선스</td><td>개인 무료</td><td>유료 구매 / 구독 ($99+)</td><td>개인 비상업 무료</td><td><strong>MIT 오픈소스 핵심 기능 영구 무료</strong> · Pro 일회성 구매 $12.99 (7일 무료 체험)</td></tr>
</tbody>
</table>

<h2>내 작업 습관에 맞는 Mac 대안 고르기</h2>
<ul>
<li><strong>ACDSee Photo Studio for Mac</strong>: Lightroom Classic을 대신할 올인원 사진 관리(DAM)와 비파괴 RAW 현상까지 한 프로그램에서 해결하고 싶다면 적합합니다.</li>
<li><strong>XnView MP</strong>: Windows·Linux·macOS에서 같은 도구를 써야 하거나 희귀한 구형 그래픽 포맷을 열어야 할 때 든든합니다.</li>
<li><strong>Flipic Lens</strong>: FastStone 특유의 가벼운 손맛—카탈로그 가져오기 없이 더블클릭 즉시 열기, 방향키 RAW 탐색, <kbd>0</kbd> 키 100% 초점 확인, Lightroom/Capture One 호환 XMP 별점 기록, HEIC/JPG 일괄 변환과 다중 인쇄—를 macOS 네이티브 속도로 되찾고 싶은 분께 가장 잘 맞습니다.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Flipic Lens 무료 화질 점검 도구: 실시간 히스토그램, 노출 과다 지브라, 포커스 피킹, 카메라 AF 측거점 오버레이" width="1600" height="992" loading="lazy"><figcaption>FastStone처럼 가볍게 열리면서도 무료 H/J/K/A 화질 점검 오버레이와 26종 카메라 RAW를 네이티브로 지원합니다</figcaption></figure>

<p>IrfanView나 꿀뷰(Honeyview)를 쓰다 맥으로 옮기셨다면 <a href="/ko/guides/irfanview-for-mac/">Mac용 IrfanView 대체 뷰어 가이드</a>와 <a href="/ko/guides/honeyview-bandiview-alternative-mac/">꿀뷰·반디뷰 Mac 대안 비교</a>도 함께 참고해 보세요.</p>""",
            "faq": [
                ("FastStone Image Viewer는 공식 Mac 버전이 있나요?", "아니요. FastStone Image Viewer는 윈도우 전용입니다. 맥에서 비슷한 즉시 폴더 탐색, 100% 초점 확인, RAW 보기와 일괄 작업 흐름을 원한다면 네이티브 앱인 Flipic Lens를 바로 대체재로 쓸 수 있습니다."),
                ("Flipic Lens에서도 FastStone처럼 꾹 눌러 100% 초점을 볼 수 있나요?", "네. 인물 눈이나 디테일에 마우스를 올린 채 0 키를 누르고 있으면 그 지점이 즉시 100%로 확대되고, 키를 떼면 바로 화면 맞춤으로 돌아옵니다. Option 키를 누른 채 드래그하면 중앙 기준 부드러운 확대·축소도 가능합니다."),
                ("Flipic Lens 무료 버전에 FastStone 주요 기능이 다 들어 있나요?", "방향키 폴더 탐색, 26종 카메라 RAW, 무료 H/J/K/A 화질 점검, 무손실 회전·자르기, HEIC/JPG/PNG 일괄 변환, 다중 인쇄·PDF 밀착 인화지, EXIF 사진 액자, 8종 필름 룩, 기본 격자·긴 스트립 콜라주, 오프라인 OCR까지 모두 MIT 오픈소스 무료 버전에 포함됩니다."),
            ],
        },
        {
            "path": "/ko/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom 사진 셀렉 느릴 때: Flipic Lens 조합 비교",
            "short": "Lightroom 사전 셀렉 비교",
            "desc": "촬영 후 수천 장 RAW를 Lightroom Classic에 바로 가져오면 느려지나요? Flipic Lens 사전 셀렉, XMP 별점 연동, 24종 필름 룩, 로컬 콜라주 작업 흐름을 비교했습니다.",
            "summary": "보정은 Lightroom에 맡기고, 가져오기 없는 고속 1차 셀렉과 24종 필름 룩·콜라주를 Flipic Lens로 분리해 카탈로그 비대화를 줄이는 방법을 비교합니다.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>맥에서 웨딩·여행·행사 사진을 작업하는 사진가라면 누구나 한 번쯤 같은 답답함을 겪습니다. 촬영을 마치고 RAW 파일 3,000장을 그대로 <strong>Lightroom Classic</strong>에 가져오면 1:1 미리보기 생성에만 한참이 걸리고, 방향키를 누를 때마다 잠깐씩 버벅이며, 몇 달만 지나도 <code>.lrcat</code> 카탈로그와 미리보기 캐시가 수십~수백 GB를 차지합니다.</p>
<p>색보정까지 Lightroom을 버릴 필요는 없습니다. 대신 <strong>1차 고속 셀렉, 당일 시안용 필름 룩 적용, 고객 전달용 콜라주 제작</strong>만 가져오기 없는 네이티브 뷰어로 빼내면 작업 시간을 크게 줄이고 카탈로그도 가볍게 유지할 수 있습니다.</p>

<h2>촬영 직후 작업 흐름: Lightroom Classic vs Flipic Lens</h2>
<table>
<thead><tr><th>작업 단계</th><th>전체 RAW를 Lightroom Classic에 바로 가져오기</th><th>Flipic Lens로 사전 셀렉 후 보정본만 Lightroom 가져오기</th></tr></thead>
<tbody>
<tr><td>SD 카드 / 외장 SSD 열기</td><td>카탈로그 가져오기 및 표준·1:1 미리보기 생성 대기</td><td><strong>가져오기·카탈로그 없음</strong> — exFAT 외장하드 17만 장 폴더도 약 2초 만에 탐색</td></tr>
<tr><td>방향키 RAW 탐색 및 초점 확인</td><td>1:1 미리보기 전에는 확대 시 ‘불러오는 중’ 지연 발생</td><td>26종 RAW를 지연 없이 방향키로 넘기고 <strong><kbd>0</kbd> 키로 즉시 100% 눈 초점 확인</strong></td></tr>
<tr><td>연사 눈 감음·초점 흔들림 거르기</td><td>한 장씩 직접 확대해 육안 비교</td><td><strong>기기 내 Apple Vision</strong>으로 연사 묶기, 눈 감음·흐린 컷을 오프라인 자동 표시</td></tr>
<tr><td>별점 및 색상 라벨 연동</td><td>Lightroom 카탈로그 내부 저장 (별도 XMP 쓰기 필요)</td><td><strong>표준 <code>.xmp</code> 사이드카와 Finder 태그에 실시간 기록</strong> — 3★ 이상만 가져와도 별점·색상 100% 유지</td></tr>
<tr><td>다중 별점 및 색상 필터</td><td>필터 바 조건 조합(<code>≥</code> / <code>≤</code> / <code>=</code>)</td><td>워크벤치에서 <strong><code>★1–★5</code> 다중 선택 칩</strong>(예: <code>1★+2★</code> 함께 내보내기), 별점 부여 <code>≤ N★</code> 및 색상 태그 중첩 필터</td></tr>
<tr><td>빠른 프리뷰 시안 및 콜라주</td><td>현상 모듈과 인쇄 모듈을 오가는 무거운 절차</td><td>내장 <strong>24종 필름 룩(8종 무료) + 블랙미스트/비네팅</strong> 및 로컬 <strong>콜라주 스튜디오</strong>(사용자 지정 픽셀·벡터 마스크·재사용 템플릿)</td></tr>
<tr><td>비용 구조</td><td>Adobe 포토그래피 플랜 월간 정기 구독</td><td>핵심 뷰어·XMP 별점·8종 필름 룩 무료(MIT) · Pro 일회성 구매 $12.99 (7일 체험)</td></tr>
</tbody>
</table>

<h2>웨딩·여행 촬영에 맞춘 3단계 실전 워크플로</h2>
<ol>
<li><strong>외장 SSD에서 바로 1차 셀렉</strong>: 메모리 카드를 외장 SSD에 복사한 뒤 Flipic Lens(또는 <kbd>⌥⌘B</kbd> 워크벤치)로 폴더를 엽니다. <kbd>0</kbd> 키로 눈 초점을 확인하면서 <kbd>1</kbd>–<kbd>5</kbd> 별점과 <kbd>6</kbd>–<kbd>9</kbd> 색상 라벨을 매기고, 연사 구간은 오프라인 눈 감음 필터로 빠르게 정리합니다.</li>
<li><strong>당일 프리뷰와 콜라주 전달</strong>: 당장 보낼 맛보기 컷은 <kbd>⇧F</kbd>를 눌러 24종 필름 룩(GPU 블랙미스트·비네팅 포함)을 얹어 바로 내보내고, 베스트 컷은 콜라주 스튜디오로 보내 다중 페이지 시안이나 EXIF 액자 이미지로 마무리합니다.</li>
<li><strong>살릴 사진만 Lightroom Classic으로 가져오기</strong>: 3★ 이상만 걸러 <kbd>⌘E</kbd>로 내보내거나 선별 컷만 Lightroom으로 가져옵니다. 카탈로그 용량이 70% 이상 줄어들고 현상 모듈 반응도 훨씬 쾌적해집니다.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Flipic Lens Pro 워크벤치: 다중 폴더 관리, 별점·색상 필터, 하단 필름스트립 및 오른쪽 EXIF 정보 패널" width="1600" height="992" loading="lazy"><figcaption>Lightroom에 가져오기 전에 외장하드에서 바로 별점과 색상 라벨을 표준 XMP로 기록하며 셀렉합니다</figcaption></figure>

<p>전문 셀렉 툴과의 세부 비교가 궁금하다면 <a href="/ko/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs Flipic Lens 비교</a>와 <a href="/ko/guides/fastrawviewer-alternative-mac/">FastRawViewer vs Flipic Lens 비교</a>도 확인해 보세요.</p>""",
            "faq": [
                ("Flipic Lens에서 매긴 별점과 색상 라벨이 Lightroom Classic에서 그대로 읽히나요?", "네. Flipic Lens는 RAW 파일에는 원본을 건드리지 않는 표준 Adobe .xmp 사이드카를, JPG/HEIC에는 내장 XMP를 기록하므로 Lightroom Classic, Bridge, Capture One에서 별점과 색상 라벨이 그대로 인식됩니다."),
                ("사전 셀렉을 Flipic Lens로 나누면 Lightroom 카탈로그 용량이 실제로 줄어드나요?", "확실히 줄어듭니다. 탈락할 연사 컷까지 3,000장 전부 가져와 1:1 미리보기를 쌓는 대신, 실제로 보정할 200~400장만 카탈로그에 넣게 되므로 디스크 공간과 미리보기 생성 시간을 크게 아낄 수 있습니다."),
                ("Lightroom 사전 셀렉 용도로만 쓰려면 Pro를 꼭 사야 하나요?", "아니요. 단일 폴더 26종 RAW 탐색, 0 키 100% 초점 확인, 1–5★ XMP 별점과 6–9 색상 태그, 무료 H/J/K/A 화질 점검, 8종 필름 룩, 조건별 내보내기는 모두 MIT 오픈소스 무료 버전에 포함되어 있습니다. 다중 폴더 워크벤치, 2–9장 동시 비교, 자유 캔버스 콜라주가 필요할 때만 Pro($12.99 일회성, 7일 체험)를 선택하시면 됩니다."),
            ],
        },
    ],
    "de": [
        {
            "path": "/de/guides/faststone-acdsee-alternative-mac/",
            "title": "FastStone & ACDSee Alternative für Mac im Vergleich (2026)",
            "short": "FastStone & ACDSee für Mac",
            "desc": "FastStone oder ACDSee am Mac vermisst? Vergleich mit ACDSee Mac, XnView MP & Flipic Lens: Pfeiltasten, 26 RAWs, 100-%-Lupe, H/J/K/A-Prüfung & Export.",
            "summary": "Praxisvergleich von FastStone, ACDSee für Mac, XnView MP und Flipic Lens für Windows-Umsteiger auf macOS.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Wer von Windows auf macOS wechselt, vermisst zwei Klassiker besonders schnell: <strong>FastStone Image Viewer</strong> und <strong>ACDSee</strong>. Beide folgen demselben unkomplizierten Prinzip: eine Datei doppelt anklicken, mit den Pfeiltasten durch den gesamten Ordner blättern, kurz auf 100 % hineinzoomen, EXIF und Histogramm prüfen und direkt stapelweise konvertieren – ganz ohne Datenbank-Import.</p>
<p>FastStone ist nie nativ für macOS erschienen, und ACDSee Photo Studio for Mac wirkt deutlich schwerer und teurer. Hier stehen FastStone (nur Windows), <strong>ACDSee Photo Studio for Mac</strong>, <strong>XnView MP</strong> und das kostenlose Open-Source-Tool <strong>Flipic Lens</strong> im direkten Praxisvergleich.</p>

<h2>FastStone vs. ACDSee Mac vs. XnView MP vs. Flipic Lens</h2>
<table>
<thead><tr><th>Funktion</th><th>FastStone Image Viewer</th><th>ACDSee Photo Studio for Mac</th><th>XnView MP</th><th>Flipic Lens (nativ für Mac)</th></tr></thead>
<tbody>
<tr><td>Native macOS-App</td><td>Nein (nur Windows)</td><td>Ja</td><td>Plattformübergreifend (Qt)</td><td><strong>Natives Swift / AppKit (~17 MB, sofort startklar)</strong></td></tr>
<tr><td>Doppelklick &amp; Pfeiltasten</td><td>Kernstärke</td><td>Verwaltungsansicht im Fokus</td><td>Möglich, langsamerer Kaltstart</td><td><strong>Ein Doppelklick öffnet das Bild, ← → blättert flüssig durch den ganzen Ordner</strong></td></tr>
<tr><td>Kamera-RAW &amp; externe Laufwerke</td><td>Gängige RAW-Formate</td><td>Umfangreich, schwerere Indizierung</td><td>Sehr breite Formatliste</td><td><strong>26 Kamera-RAW-Formate ohne Import</strong>; 170.000-Bilder-Ordner auf exFAT öffnet in ~2 s</td></tr>
<tr><td>100-%-Fokuslupe &amp; Bildprüfung</td><td>Linksklick halten für Lupe</td><td>1:1-Zoom &amp; Histogramm</td><td>Klassischer Zoom-Wechsel</td><td><strong><kbd>0</kbd> gedrückt halten für 100-%-Fokus am Cursor</strong> + kostenlose <kbd>H/J/K/A</kbd>-Overlays (Histogramm, Zebras, Peaking, AF-Feld)</td></tr>
<tr><td>Filter, Collage &amp; EXIF-Rahmen</td><td>Basis-Korrekturen &amp; Kontaktbogen</td><td>Kompletter Editor + DAM</td><td>Einfache Filter &amp; Bildstreifen</td><td><strong>24 Film-Looks (8 kostenlos + Black Mist/Vignette)</strong>, Collage-Studio &amp; kostenlose EXIF-Fotorahmen</td></tr>
<tr><td>Preis &amp; Lizenz</td><td>Privat kostenlos</td><td>Kauf / Abo ($99+)</td><td>Privat kostenlos</td><td><strong>MIT Open-Source-Kern dauerhaft kostenlos</strong> · Pro Einmalkauf $12.99 (7-Tage-Test)</td></tr>
</tbody>
</table>

<h2>Welche Mac-Alternative passt zu deinem Alltag?</h2>
<ul>
<li><strong>ACDSee Photo Studio for Mac</strong> lohnt sich, wenn du eine komplette Bildverwaltung (DAM) samt RAW-Entwicklung suchst und Lightroom Classic ersetzen möchtest.</li>
<li><strong>XnView MP</strong> spielt seine Stärke aus, wenn du unter Windows, Linux und macOS dieselbe Oberfläche willst oder seltene ältere Grafikformate öffnen musst.</li>
<li><strong>Flipic Lens</strong> trifft genau das direkte, leichte FastStone-Gefühl auf dem Mac: ohne Katalog doppelt anklicken, RAWs mit den Pfeiltasten durchsehen, mit <kbd>0</kbd> die Schärfe bei 100 % prüfen, Standard-XMP-Sterne für Lightroom/Capture One schreiben und HEIC/JPG-Stapelkonvertierung oder Kontaktbögen direkt erledigen.</li>
</ul>

<figure><img class="shot" src="{{SHOTS}}inspect-suite-en.webp" alt="Kostenlose Bildprüfung in Flipic Lens: Live-Histogramm, Lichter-Zebras, Fokus-Peaking und Kamera-AF-Feld" width="1600" height="992" loading="lazy"><figcaption>So flink wie FastStone unter Windows – mit kostenlosen H/J/K/A-Prüf-Overlays und 26 Kamera-RAW-Formaten nativ auf macOS</figcaption></figure>

<p>Du kommst eher von IrfanView oder Honeyview? Dann lies auch unseren <a href="/de/guides/irfanview-for-mac/">IrfanView-Alternativen-Guide für Mac</a> und den <a href="/de/guides/honeyview-bandiview-alternative-mac/">Honeyview-/BandiView-Vergleich für macOS</a>.</p>""",
            "faq": [
                ("Gibt es FastStone Image Viewer offiziell für den Mac?", "Nein. FastStone Image Viewer erscheint ausschließlich für Windows. Flipic Lens bringt das gleiche direkte Ordnerblättern, die 100-%-Fokuslupe, RAW-Unterstützung und Stapelwerkzeuge nativ auf macOS."),
                ("Hat Flipic Lens eine Halte-Lupe wie in FastStone?", "Ja. Zeige auf ein Auge oder feine Details und halte die Taste 0 gedrückt, um sofort an der Cursor-Position auf 100 % zu zoomen; beim Loslassen springt das Bild wieder auf Fenstergröße. Mit Option + Ziehen zoomst du stufenlos um die Bildmitte."),
                ("Welche FastStone-Funktionen sind in Flipic Lens kostenlos?", "Ordnerblättern per Pfeiltasten, 26 Kamera-RAW-Formate, H/J/K/A-Prüf-Overlays, verlustfreies Drehen, Stapelkonvertierung (HEIC/JPG/PNG), Mehrfachdruck/PDF-Kontaktbogen, EXIF-Fotorahmen, 8 Film-Looks, Standard-Collage-Raster und Offline-OCR sind dauerhaft kostenlos und MIT Open Source."),
            ],
        },
        {
            "path": "/de/guides/lightroom-culling-alternative-mac/",
            "title": "Lightroom Classic zu langsam zum Aussortieren? Flipic Lens",
            "short": "Schneller vor Lightroom sichten",
            "desc": "Tausende RAWs nach dem Shooting in Lightroom Classic laden? Vergleich mit Flipic Lens: Culling ohne Katalog, XMP-Sterne, 24 Film-Looks & Collage-Studio.",
            "summary": "Bearbeitung bleibt in Lightroom, aber ohne Katalog-Ballast: Vor-Culling, 24 Film-Looks und lokale Collagen in Flipic Lens im Vergleich.",
            "updated": "2026-12-28",
            "published": "2026-12-28",
            "title_suffix": False,
            "body": """<p>Fast jede Hochzeits-, Event- oder Reisefotografin am Mac kennt denselben Engpass: Nach dem Shooting landen 3.000 RAW-Dateien direkt in <strong>Lightroom Classic</strong>, der Rechner rendert minutenlang 1:1-Vorschauen, beim Blättern stockt jedes Bild kurz – und nach einigen Monaten fressen <code>.lrcat</code>-Katalog und Vorschau-Caches Dutzende Gigabyte Speicherplatz.</p>
<p>Für die feine Farbbearbeitung musst du Lightroom nicht aufgeben. Wenn du aber <strong>Erstsichtung (Culling), schnelle Vorschau-Looks und Kunden-Collagen</strong> in einen nativen Betrachter ohne Katalog auslagerst, sparst du nach jedem Auftrag spürbar Zeit und hältst deinen Lightroom-Katalog dauerhaft schlank.</p>

<h2>Nach dem Shooting: Lightroom Classic vs. Flipic Lens</h2>
<table>
<thead><tr><th>Arbeitsschritt</th><th>Alle RAWs direkt in Lightroom Classic importieren</th><th>Vor-Culling in Flipic Lens → nur Favoriten in Lightroom</th></tr></thead>
<tbody>
<tr><td>SD-Karte / externe SSD öffnen</td><td>Zwingend Katalog-Import &amp; Aufbau von Standard-/1:1-Vorschauen</td><td><strong>Kein Import, kein Katalog</strong>; selbst 170.000 Bilder auf exFAT-SSDs öffnen in ~2 Sekunden</td></tr>
<tr><td>RAWs blättern &amp; Schärfe prüfen</td><td>Kurzes „Wird geladen …“-Warten ohne fertige 1:1-Vorschau</td><td>Verzögerungsfreies Pfeiltasten-Blättern durch 26 RAW-Formate; <strong><kbd>0</kbd> halten für sofortigen 100-%-Augenfokus</strong></td></tr>
<tr><td>Serien, geschlossene Augen &amp; Unschärfe</td><td>Manuelles Vergleichen Bild für Bild</td><td><strong>Lokales Apple Vision</strong> gruppiert Serien und markiert geschlossene Augen sowie unscharfe Treffer komplett offline</td></tr>
<tr><td>Sterne &amp; Farbmarkierungen</td><td>Liegen zunächst nur im Lightroom-Katalog</td><td><strong>Direkt in Standard-<code>.xmp</code>-Sidecars</strong> &amp; Finder-Tags geschrieben; beim Import der 3★+-Auswahl kommen alle Sterne und Farben sauber mit</td></tr>
<tr><td>Mehrfach-Sterne- &amp; Farbfilter</td><td>Filterleiste mit <code>≥</code> / <code>≤</code> / <code>=</code></td><td>Workbench bietet <strong>Mehrfachauswahl per <code>★1–★5</code>-Chips</strong> (z. B. <code>1★ + 2★</code> gemeinsam exportieren), bewertete <code>≤ N★</code> &amp; Farb-Kombifilter</td></tr>
<tr><td>Schnelle Teaser &amp; Collagen</td><td>Schwerfälliger Wechsel zwischen Entwickeln- und Druckmodul</td><td>Integrierte <strong>24 Film-Looks (8 kostenlos) + Black Mist/Vignette</strong> sowie lokales <strong>Collage-Studio</strong> (eigene Pixelmaße, Vektormasken, Vorlagen)</td></tr>
<tr><td>Laufende Kosten</td><td>Monatliches Adobe-Abo</td><td>Kern-Viewer + XMP-Sterne + 8 Looks kostenlos (MIT) · Pro Einmalkauf $12.99 (7-Tage-Test)</td></tr>
</tbody>
</table>

<h2>Ein schlanker 3-Schritte-Workflow für Hochzeit &amp; Reise</h2>
<ol>
<li><strong>Direkt von der externen SSD aussortieren</strong>: Kopiere die Speicherkarte auf die SSD, öffne den Ordner in Flipic Lens (oder in der <kbd>⌥⌘B</kbd>-Workbench), prüfe per <kbd>0</kbd>-Taste den Augenfokus, vergib <kbd>1</kbd>–<kbd>5</kbd> Sterne sowie <kbd>6</kbd>–<kbd>9</kbd> Farbmarkierungen und lass Serien offline auf Blinzler prüfen.</li>
<li><strong>Noch am selben Tag erste Teaser liefern</strong>: Mit <kbd>⇧F</kbd> testest du 24 Film-Looks (inkl. GPU-Black-Mist &amp; Vignette) für schnelle Vorschau-JPGs – oder schickst Favoriten direkt ins Collage-Studio für mehrseitige Übersichten und EXIF-Rahmen.</li>
<li><strong>Nur die echten Treffer in Lightroom Classic laden</strong>: Filtere auf 3★+ und exportiere bzw. importiere per <kbd>⌘E</kbd> nur die Auswahl nach Lightroom. Dein Katalog bleibt 70–85 % kleiner und spürbar reaktionsschneller.</li>
</ol>

<figure><img class="shot" src="{{SHOTS}}pro-workbench-en.webp" alt="Flipic Lens Pro Workbench: Mehrere Shooting-Ordner, Sterne- und Farbfilter, Filmstreifen und angedockte EXIF-Infos" width="1600" height="992" loading="lazy"><figcaption>Direkt auf der externen SSD sichten und Standard-XMP-Sterne sowie Farbtags schreiben, bevor Lightroom den Ordner überhaupt öffnet</figcaption></figure>

<p>Du vergleichst auch mit spezialisierten Culling-Tools? Lies unsere Praxisvergleiche <a href="/de/guides/photo-mechanic-alternative-mac/">Photo Mechanic vs. Flipic Lens</a> und <a href="/de/guides/fastrawviewer-alternative-mac/">FastRawViewer vs. Flipic Lens</a>.</p>""",
            "faq": [
                ("Übernimmt Lightroom Classic die Sterne und Farbmarkierungen aus Flipic Lens?", "Ja. Flipic Lens schreibt Standard-Adobe-XMP-Sidecar-Dateien für RAWs (die RAW-Datei bleibt unangetastet) sowie eingebettetes XMP für JPEG/HEIC. Lightroom Classic, Bridge und Capture One lesen Sterne und Farbmarkierungen beim Import automatisch ein."),
                ("Verhindert Vor-Culling in Flipic Lens wirklich aufgeblähte Lightroom-Kataloge?", "Ja. Statt 3.000 RAW-Aufnahmen inklusive verworfener Serien zu importieren und gigabyteweise 1:1-Vorschauen aufzubauen, landen nur die 200–400 echten Favoriten im Lightroom-Katalog."),
                ("Reicht die kostenlose Version von Flipic Lens als Vor-Culler für Lightroom?", "Ja. Ordner-RAW-Sichtung (26 Formate), 100-%-Fokus per 0-Taste, 1–5★ XMP-Sterne, 6–9 Farbmarkierungen, kostenlose H/J/K/A-Prüf-Overlays, 8 Film-Looks und gefilterter Export stecken im kostenlosen MIT-Open-Source-Kern. Pro ($12.99 Einmalkauf, 7-Tage-Test) brauchst du erst für Multi-Ordner-Workbench, 2–9-Bild-Vergleich und freie Leinwand im Collage-Studio."),
            ],
        },
    ],
}
