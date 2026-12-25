"""Localized site content packs for ja, zh-hant, ko, de, fr, es."""
from importlib import import_module

EXTRA_LOCALE_MODULES = [
    ("ja", "locales.ja", "locales.ja_extra"),
    ("zh-hant", "locales.zh_hant", "locales.zh_hant_extra"),
    ("ko", "locales.ko", "locales.ko_extra"),
    ("de", "locales.de", "locales.de_extra"),
    ("fr", "locales.fr", "locales.fr_extra"),
    ("es", "locales.es", "locales.es_extra"),
]


def load_extra_locales(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> list[dict]:
    packs = []
    for code, mod_name, extra_name in EXTRA_LOCALE_MODULES:
        mod = import_module(mod_name)
        pack = mod.get_locale(SIZE, UPDATED, SHOTS, STORE_NAME)
        if pack.get("code") != code:
            raise ValueError(f"Locale code mismatch in {mod_name}: {pack.get('code')} != {code}")
        try:
            extra_mod = import_module(extra_name)
        except ModuleNotFoundError:
            extra_mod = None
        if extra_mod is not None:
            extra = extra_mod.get_extra(SIZE, UPDATED, SHOTS, STORE_NAME)
            if extra.get("code") != code:
                raise ValueError(f"Locale code mismatch in {extra_name}: {extra.get('code')} != {code}")
            pack["T"].update(extra.get("t_patch", {}))
            seen_paths = {g["path"] for g in pack["GUIDES"]}
            for g in extra.get("extra_guides", []):
                if g["path"] not in seen_paths:
                    pack["GUIDES"].append(g)
                    seen_paths.add(g["path"])
            if extra.get("guides_hub"):
                pack["GUIDES_HUB"] = extra["guides_hub"]
            if extra.get("changelog"):
                pack["CHANGELOG"] = extra["changelog"]
        packs.append(pack)
    return packs


LITE_LOCALE_MODULES = [
    ("it", "locales.it"),
    ("ru", "locales.ru"),
    ("vi", "locales.vi"),
    ("tr", "locales.tr"),
    ("pt-br", "locales.pt_br"),
    ("ar", "locales.ar"),
]


def load_lite_locales(SIZE: str, UPDATED: str, SHOTS: str, STORE_NAME: str = "") -> list[dict]:
    from locales.lite_expansion import load_lite_expansion
    expansion = load_lite_expansion(SHOTS)
    packs = []
    for code, mod_name in LITE_LOCALE_MODULES:
        mod = import_module(mod_name)
        pack = mod.get_locale(SIZE, UPDATED, SHOTS, STORE_NAME)
        if pack.get("code") != code:
            raise ValueError(f"Lite locale code mismatch in {mod_name}: {pack.get('code')} != {code}")
        seen = {g["path"] for g in pack["GUIDES"]}
        for g in expansion.get(code, []):
            if g["path"] not in seen:
                pack["GUIDES"].append(g)
                seen.add(g["path"])
        packs.append(pack)
    return packs
