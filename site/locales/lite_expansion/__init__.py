"""10 high-intent competitor & feature guides expanded into the 6 Lite locales (ru, it, tr, pt-br, vi, ar)."""
import importlib
from pathlib import Path


def load_lite_expansion(shots_url):
    """Return {lang: [guide_dict, ...]} with {{SHOTS}} resolved and defaults normalized."""
    out = {}
    d = Path(__file__).resolve().parent
    for p in sorted(d.glob("*.py")):
        if p.name.startswith("_"):
            continue
        mod = importlib.import_module(f"locales.lite_expansion.{p.stem}")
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
                item.setdefault("published", "2026-12-25")
                item.setdefault("updated", "2026-12-25")
                resolved.append(item)
            out.setdefault(lang, []).extend(resolved)
    return out
