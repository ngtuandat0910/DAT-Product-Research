#!/usr/bin/env python3
"""Verify published source bytes and optionally create an isolated Python environment."""
import argparse, hashlib, json, os, pathlib, subprocess, sys, venv
ROOT=pathlib.Path(__file__).resolve().parent
def verify(root):
    manifest=json.loads((root/'distribution-manifest.json').read_text(encoding='utf8'))
    if manifest['version']!='3.1.1':raise RuntimeError('Wrong release')
    for name,(size,expected) in manifest['files'].items():
        p=root/name
        if not p.resolve().is_relative_to(root.resolve()) or not p.is_file() or p.is_symlink():raise RuntimeError('Missing or unsafe '+name)
        raw=p.read_bytes()
        if (len(raw),hashlib.sha256(raw).hexdigest())!=(size,expected):raise RuntimeError('SHA-256 mismatch '+name)
    return len(manifest['files'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--install-deps',action='store_true');p.add_argument('--verify-only',action='store_true');a=p.parse_args()
    if sys.version_info<(3,10):raise RuntimeError('Python 3.10+ required')
    if a.verify_only and a.install_deps:p.error('Select one mode')
    print('Verified files:',verify(ROOT),flush=True)
    if a.verify_only:return 0
    exe=sys.executable
    if a.install_deps:
        env=ROOT/'.venv'
        venv.EnvBuilder(with_pip=True).create(env)
        exe=str(env/('Scripts/python.exe' if os.name=='nt' else 'bin/python'))
        subprocess.check_call([exe,'-m','pip','install','--disable-pip-version-check','-r',str(ROOT/'requirements-tested.txt')])
    print('Python executable:',exe,flush=True)
    return subprocess.call([exe,str(ROOT/'skills/dat-report-runtime/scripts/dat_runtime.py'),'diagnose','--package',str(ROOT)],cwd=ROOT)
if __name__=='__main__':
    try:raise SystemExit(main())
    except Exception as e:print('BLOCKED:',e,file=sys.stderr);raise SystemExit(2)
