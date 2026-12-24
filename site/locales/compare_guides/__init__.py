"""4 new comparison guides (3 collage comparisons + Honeyview/Bandiview for Mac) across all 14 locales."""
import importlib
from pathlib import Path


def load_compare_guides(shots_url):
    """Return {lang: [guide_dict, ...]} with {{SHOTS}} resolved to current hashed shots URL."""
    out = {}
    d = Path(__file__).resolve().parent
    for p in sorted(d.glob("*.py")):
        if p.name.startswith("_"):
            continue
        mod = importlib.import_module(f"locales.compare_guides.{p.stem}")
        part = getattr(mod, "GUIDES_ADD", None)
        if not isinstance(part, dict):
            continue
        for lang, items in part.items():
            resolved = []
            for g in items:
                item = dict(g)
                item["body"] = (
                    item["body"]
                    .replace("{{SHOTS}}/", shots_url)
                    .replace("{{SHOTS}}", shots_url)
                )
                item.setdefault("howto", [])
                item.setdefault("title_suffix", True)
                item.setdefault("faq", [])
                resolved.append(item)
            out.setdefault(lang, []).extend(resolved)
    return out
