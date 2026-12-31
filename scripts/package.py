"""Build a reproducible skill-only distribution. Requires Python 3."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
name = "natural-chinese"
skill = root / "skills" / name
files = {"LICENSE": root / "LICENSE", "SKILL.md": skill / "SKILL.md"}
for f in sorted((skill / "references").rglob("*.md")):
    files[f.relative_to(skill).as_posix()] = f
out = root / "dist" / (name + ".zip")
out.parent.mkdir(exist_ok=True)
with ZipFile(out, "w") as z:
    for path, f in sorted(files.items()):
        entry = ZipInfo(name + "/" + path, (1980, 1, 1, 0, 0, 0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        z.writestr(entry, f.read_bytes(), compress_type=ZIP_DEFLATED)
print(out.name)
