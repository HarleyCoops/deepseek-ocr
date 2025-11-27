from pathlib import Path
from collections import Counter
import json
import sys

# Force utf-8 for stdout to handle special chars in terminal
sys.stdout.reconfigure(encoding='utf-8')

sources = [
    "cegihalanguageth00dorsuoft_djvu.txt",
]

counts = Counter()
for src in sources:
    if Path(src).exists():
        text = Path(src).read_text(encoding="utf-8", errors="ignore")
        counts.update(ch for ch in text if ord(ch) > 127)
    else:
        print(f"Warning: Source file {src} not found.")

alphabet = sorted(set(counts))
output_path = Path("data/cegiha_alphabet.json")
output_path.parent.mkdir(exist_ok=True, parents=True)

output_path.write_text(
    json.dumps({"alphabet": alphabet, "counts": counts.most_common()}, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

print(f"Unique non-ASCII chars: {len(alphabet)}")
print("Char\tCode\tCount")
for ch, n in counts.most_common():
    cp = f"U+{ord(ch):04X}"
    safe = ch if ch.isprintable() else repr(ch)
    try:
        print(f"{safe}\t{cp}\t{n}")
    except UnicodeEncodeError:
        # Fallback for terminals that can't display the char
        print(f"(U+{ord(ch):04X})\t{cp}\t{n}")

