#!/usr/bin/env python3
"""Repareer bekende fouten in een samengevoegde, uitgepakte pack.

Gebruik:
    python3 tools/fix_pack.py <uitgepakte-pack-map>

Het script past de map ter plekke aan. Daarna kun je er met merge_packs.py weer een zip
van maken (geef de map dan als enige pack op), dan wordt alles ook opnieuw gecontroleerd.

Wat het doet:
1. Vaste reparaties voor verwijzingen naar bestanden die niet bestaan maar wel een
   juiste tegenhanger hebben (zie FIXES hieronder).
2. Modellen met eigen "elements" en een "parent" die niet bestaat: de parent wordt weggehaald.
   Blockbench zet daar soms de eigen naam neer, en dan laadt Minecraft het model niet.
3. Geluiden in sounds.json die naar een niet-bestaand .ogg-bestand wijzen worden uit de lijst
   gehaald. Het geluid blijft bestaan (eventueel met een lege lijst), zodat plugins die het
   afspelen geen foutmelding geven.
"""
import json
import sys
from pathlib import Path

VANILLA_PREFIXES = ("block/", "item/", "entity/", "builtin/")

# (bestand, oude waarde, nieuwe waarde): exacte tekstvervanging in een JSON-bestand.
FIXES = [
    # Particle-texture verwees naar een niet-bestaande 'cannon_box'; de krat-texture is de echte.
    ("assets/littleroom_cannon/models/cannon_box.json", '"cannon_box"', '"littleroom_cannon:crate"'),
    ("assets/littleroom_cannon/models/ball_box.json", '"cannon_box"', '"littleroom_cannon:crate"'),
    # Particle 'book' bestaat niet; de boek-texture van hetzelfde model wel.
    ("assets/minecraft/models/custom/misc/title_wizard/wizard_book.json",
     '"particle":"book"', '"particle":"nlg:custom/misc/title_wizard/book"'),
    # megmeat.png staat in custom/misc, niet in custom/food.
    ("assets/minecraft/models/custom/misc/megmeat.json",
     "nlg:custom/food/megmeat", "nlg:custom/misc/megmeat"),
    # De boulder van de catapult staat in Model Engine (zo stond het ook in v2).
    ("assets/minecraft/items/ink_sac.json",
     '"littleroom_catapult:boulder"', '"modelengine:lr_catapult_boulder/rock"'),
    # Geluiden die onder een iets andere naam of map staan.
    ("assets/embandits1/sounds.json",
     '"custom/mobs/embandit1/channelattack1"', '"custom/mobs/embandit1/channelattack"'),
    ("assets/embandits1/sounds.json",
     '"custom/spell/fallenreaper/attack4reaper1"', '"custom/spell/fallenhero/attack4reaper1"'),
    ("assets/emphnmr/sounds.json",
     '"custom/spell/fallenreaper/attack4reaper1"', '"custom/spell/fallenhero/attack4reaper1"'),
]


def split_id(ref: str, default_ns: str = "minecraft"):
    ns, _, path = ref.partition(":") if ":" in ref else (default_ns, "", ref)
    return ns, path


def apply_fixes(root: Path):
    for rel, old, new in FIXES:
        f = root / rel
        if not f.exists():
            continue
        text = f.read_text(encoding="utf-8")
        # Ook zonder spaties na de dubbele punt laten werken.
        if old not in text and old.replace('":"', '": "') in text:
            old, new = old.replace('":"', '": "'), new.replace('":"', '": "')
        if old in text:
            f.write_text(text.replace(old, new), encoding="utf-8")
            print(f"fixed: {rel}: {old} -> {new}")


def fix_parents(root: Path):
    for f in root.glob("assets/*/models/**/*.json"):
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig"))
        except (ValueError, UnicodeDecodeError):
            continue
        parent = data.get("parent") if isinstance(data, dict) else None
        if not isinstance(parent, str) or "elements" not in data:
            continue
        ns, path = split_id(parent)
        if ns == "minecraft" and path.startswith(VANILLA_PREFIXES):
            continue
        if (root / "assets" / ns / "models" / f"{path}.json").exists():
            continue
        del data["parent"]
        f.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"fixed: {f.relative_to(root)}: parent '{parent}' weggehaald")


def fix_sounds(root: Path):
    for f in root.glob("assets/*/sounds.json"):
        data = json.loads(f.read_text(encoding="utf-8-sig"))
        changed = False
        for event, spec in data.items():
            kept = []
            for s in spec.get("sounds", []):
                name = s if isinstance(s, str) else s.get("name", "")
                is_event = isinstance(s, dict) and s.get("type") == "event"
                ns, path = split_id(name)
                if is_event or (root / "assets" / ns / "sounds" / f"{path}.ogg").exists():
                    kept.append(s)
                else:
                    print(f"removed: {f.relative_to(root)}: '{name}' (event '{event}') bestaat niet")
                    changed = True
            spec["sounds"] = kept
        if changed:
            f.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1])
    apply_fixes(root)
    fix_parents(root)
    fix_sounds(root)


if __name__ == "__main__":
    main()
