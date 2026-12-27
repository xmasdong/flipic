"""New Pro page visual sections for Freeform Collage & Poster Studio and Pro EXIF & Copyright Proof (all 14 locales)."""
import html
import importlib
from pathlib import Path


def _esc(s):
    return html.escape(s, quote=True)


DATA = {
    "zh": {
        "collage": {
            "h": "底图自由拼、矢量形状与可复用模板",
            "body": (
                "常规网格和横竖长图在免费版里就能用。Pro 打开了<strong>底图自由画布</strong>：框选几张照片就能局部排成 2×2 或 3×3，背景和旁边的照片不动；内置纸纹、渐变和本地底图库，也可以把整组存进成品盒拖回来接着改。"
                "1.3.0 起进一步支持自由输入画布像素尺寸（300–12,000 px，含 A4 / A3 / 跨页预设）、内置可缩放的大缩略图选片器、整页与单张 24 款胶片风格滤镜、照片亮度调节、Option 拖动复制、带原生吸管的实时取色模块，以及按最新拖动顺序智能吸附重排与两图一键互换；多页画册支持全页共享标尺参考线（<kbd>⌘R</kbd>）、跨页原位粘贴、跨页已用照片标记与一键「只看未用」，做好的整页还能存成 <code>.flipiclayout</code> 模板，下次换一组照片点「按顺序填入」直接出图。"
            ),
            "shots": [
                ("collage-poster-shapes.webp", "自由画布里的矢量形状工具、海报字组与右侧外观设置", "矢量形状与海报排版"),
                ("collage-poster-template.webp", "导出 .flipiclayout 模板：装饰框与文字保留，拱门和圆形照片变成编号虚线框", "存为可复用的异形模板"),
            ],
        },
        "exif": {
            "h": "专业 EXIF、自定义侧栏与原创版权证明",
            "body": (
                "平时看快门、光圈和镜头按 <kbd>I</kbd> 就行（免费）。如果手里有两台同型号机身混着拍，或者需要查快门次数和举证维权，在 Pro 里按 <kbd>⌘I</kbd> 可以搜索 60+ 项 EXIF 与厂商 MakerNotes，读取机身序列号、镜头序列号和快门次数。"
                "点亮或取消图钉即可完全自定义侧栏「常用」与「全部」的显示字段；也能直接在本机离线导出「原创作品权属与元数据证明」PDF / PNG，附带硬件指纹、同机身相邻未公开底片和原图 SHA-256 哈希。"
            ),
            "shots": [
                ("pro-exif.webp", "Pro ⌘I 专业 EXIF 面板，可搜索全部字段并用图钉固定到侧栏", "⌘I 搜索序列号与快门次数"),
                ("copyright-proof.webp", "本机离线生成的原创版权与元数据证明 PDF", "离线导出原创版权证明"),
            ],
        },
    },
    "en": {
        "collage": {
            "h": "Freeform collage canvas, vector shapes &amp; reusable templates",
            "body": (
                "Standard grids and photo strips are free. Pro unlocks the <strong>Freeform Canvas</strong>: select a few shots to arrange a local 2×2 or 3×3 grid without moving the backdrop or other photos, choose paper, gradient or custom backgrounds, and save reusable groups to the Output Box. "
                "Add rectangles, ellipses, arches, capsules, stars, lines or hollow outline frames—drop any photo into a closed shape to mask it, style poster typography with line height, glyph shadows, outlines and auto-EXIF pills, set custom pixel canvas sizes (300–12,000 px), pick shots in the built-in large-thumbnail picker, apply 24 film &amp; style looks (page-wide or per photo), tweak brightness, Option-drag to duplicate, sample live colors with a native eyedropper, snap grids in your latest dragged visual order, align multi-page albums with shared pixel rulers &amp; guides (<kbd>⌘R</kbd>), and export reusable <code>.flipiclayout</code> templates."
            ),
            "shots": [
                ("collage-poster-shapes.webp", "Vector shape tools, poster presets and live inspector on the Freeform Canvas", "Vector shapes & poster layout"),
                ("collage-poster-template.webp", "Exported .flipiclayout template keeping decorative frames and text while turning arch and circle photos into numbered placeholders", "Reusable .flipiclayout templates"),
            ],
        },
        "exif": {
            "h": "Pro EXIF Inspector, custom sidebar &amp; offline copyright proof",
            "body": (
                "Press <kbd>I</kbd> anytime for free camera settings. When you shoot with two bodies of the same model or need hardware proof, press <kbd>⌘I</kbd> in Pro to search 60+ EXIF and MakerNotes tags—including body serial number, lens serial number and shutter count. "
                "Pin or unpin fields to customize both Essentials and All in the sidebar, or export an offline Original Work Ownership &amp; Metadata Proof PDF/PNG with hardware fingerprints, adjacent unpublished shots from the same camera and SHA-256 hashes."
            ),
            "shots": [
                ("pro-exif-en.webp", "Pro EXIF Inspector (⌘I) searching body/lens serial numbers and shutter count with pinned sidebar fields", "⌘I serials & shutter count"),
                ("copyright-proof-en.webp", "Offline Original Work Ownership & Metadata Proof PDF generated locally on Mac", "Offline copyright proof PDF"),
            ],
        },
    },
}

_LOADED = False


def load_pro_studio_locales():
    global _LOADED
    if _LOADED:
        return
    _LOADED = True
    d = Path(__file__).resolve().parent / "locales" / "pro_studio_i18n"
    if not d.exists():
        return
    for p in sorted(d.glob("*.py")):
        if p.name.startswith("_"):
            continue
        mod = importlib.import_module(f"locales.pro_studio_i18n.{p.stem}")
        extra = getattr(mod, "DATA", None)
        if isinstance(extra, dict):
            DATA.update(extra)


def render_pro_studio_blocks(lang, pro_shot):
    load_pro_studio_locales()
    d = DATA.get(lang) or DATA["en"]
    blocks = []
    for key in ("collage", "exif"):
        sec = d[key]
        pair = "".join(
            f"<figure>{pro_shot(img, alt)}<figcaption>{_esc(cap)}</figcaption></figure>"
            for img, alt, cap in sec["shots"]
        )
        blocks.append(f"""<section class="pro-pair" id="pro-{key}">
  <div class="pro-split"><h2>{sec['h']}</h2><p>{sec['body']}</p></div>
  <div class="pair">{pair}</div>
</section>
""")
    return "".join(blocks)
