"""Build portable plugin and verify shared sources against frozen runtime."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def verify(root=ROOT):
    plugin = root / "plugin/dat-product-research"
    runtime = root / "product-research/runtime/v3.1.1"
    version = (root / "VERSION").read_text().strip()
    for manifest in ("plugin.json", ".codex-plugin/plugin.json"):
        m = json.loads((plugin / manifest).read_text())
        if m["name"] != "dat-product-research" or m["version"] != version:
            raise ValueError("Manifest mismatch: " + manifest)
    if (plugin / "mcp.json").exists():
        raise ValueError("Default package must not register remote MCP")
    skills = sorted(plugin.glob("skills/*/SKILL.md"))
    if len(skills) != 18:
        raise ValueError("Expected 18 Skills")
    for skill in skills:
        s = skill.read_text(encoding="utf-8")
        if not s.startswith("---\nname: " + skill.parent.name + "\n") or "execution-policy-v4.md" not in s:
            raise ValueError("Invalid Skill: " + str(skill))
    for f in plugin.rglob("*"):
        if f.is_symlink():
            raise ValueError("Symlinks not allowed")
        if f.is_file() and f.suffix == ".json":
            json.loads(f.read_text(encoding="utf-8"))
        if f.is_file() and f.suffix == ".py":
            compile(f.read_bytes(), str(f), "exec")
            canonical = runtime / f.relative_to(plugin)
            if canonical.is_file() and canonical.read_bytes() != f.read_bytes():
                raise ValueError("Runtime source drift: " + str(f))
    logo = plugin / "skills/dat-product-research/assets/dat-logo-user-20261129.png"
    if hashlib.sha256(logo.read_bytes()).hexdigest() != "0837f3d51e6d695337558b608ef53ff1193f723aa4a02959e70b62bb0dba4fa5":
        raise ValueError("Logo integrity mismatch")
    return version

def build(out, root=ROOT):
    version = verify(root)
    plugin = root / "plugin/dat-product-research"
    out.mkdir(parents=True, exist_ok=True)
    archive = out / ("DAT_Product_Research_v" + version + ".zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(plugin.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc":
                info = zipfile.ZipInfo(f.relative_to(plugin).as_posix(), (2020,1,1,0,0,0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, f.read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(digest + "  " + archive.name + "\n")
    return archive

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT / "dist")
    print(build(p.parse_args().out))
