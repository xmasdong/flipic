"""Wave 2 expansion: 2 new 14-locale comparisons (FastStone/ACDSee, Lightroom Culling) + 3 lite-locale gap fills (ApolloOne, .cube LUT/24 Film Looks, Focus/Histogram/Zebra)."""
import importlib
from pathlib import Path


def load_compare_guides_v2(shots_url):
    """Return {lang: [guide_dict, ...]} with {{SHOTS}} resolved to current hashed shots URL."""
    out = {}
    d = Path(__file__).resolve().parent
    for p in sorted(d.glob("*.py")):
        if p.name.startswith("_"):
            continue
        mod = importlib.import_module(f"locales.compare_guides_v2.{p.stem}")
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
                item.setdefault("title_suffix", False)
                item.setdefault("faq", [])
                resolved.append(item)
            out.setdefault(lang, []).extend(resolved)
    return out
