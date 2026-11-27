"""يحمّل نص رواية ورش من مجموعة Abdou/quran-riwayat (Hugging Face)
ويكتب data/warsh/001.json … 114.json بالشكل {"surah": n, "verses": [...]}.
"""
import json, re, pathlib
from datasets import load_dataset

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "warsh"
OUT.mkdir(parents=True, exist_ok=True)

def split_verses(text: str):
    text = text.strip()
    if "\n" in text:
        parts = text.split("\n")
    else:
        parts = re.split(r"\s*(?:۝|﴿?\s*[0-9٠-٩]+\s*﴾)\s*[0-9٠-٩]*\s*", text)
    return [re.sub(r"\s+", " ", p).strip() for p in parts if p.strip()]

ds = load_dataset("Abdou/quran-riwayat", split="train")
rows = [r for r in ds if r["riwayah"] == "warsh"]
print(f"سور ورش الموجودة: {len(rows)} (المتوقع 114)")
for r in rows:
    verses = split_verses(r["text"])
    path = OUT / f"{int(r['surah']):03d}.json"
    path.write_text(json.dumps({"surah": int(r["surah"]), "verses": verses}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{path.name}: {len(verses)} آية")
