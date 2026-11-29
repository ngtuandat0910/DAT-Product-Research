#!/usr/bin/env python3
"""Acquire the approved GitHub release into a writable executor, then run real preflight."""
import argparse, hashlib, json, os, pathlib, shutil, stat, subprocess, sys, tempfile, urllib.request, urllib.parse, zipfile
P=pathlib.Path
VERSION='3.1.1'
RELEASE_URL='https://github.com/ngtuandat0910/DAT-Product-Research/releases/download/dat-runtime-v3.1.1/DAT_Acceptance_Runtime_v3.1.1.zip'
ARCHIVE_SHA='c68fdd67cffcfac873ecd64162c367fa146c3495e8ec59c0e55f2f1e684d0df6'
MANIFEST_SHA='992cffd9e015a94a3ecf729109329e4e087421d0eafe4f6ddf7a36152207a338'
MAX=32*1024*1024
class Blocked(Exception): pass

def sha(b):return hashlib.sha256(b).hexdigest()
def safe_name(n):
    p=pathlib.PurePosixPath(n)
    if not n or n.startswith('/') or '\\' in n or ':' in n or '\x00' in n or '..' in p.parts or p.as_posix()!=n:raise Blocked('Unsafe archive path')
    return n

def manifest_bytes(raw):
    if sha(raw)!=MANIFEST_SHA:raise Blocked('Distribution manifest SHA-256 mismatch')
    m=json.loads(raw.decode('utf-8'))
    if m.get('version')!=VERSION or not isinstance(m.get('files'),dict):raise Blocked('Incorrect distribution version')
    for n,v in m['files'].items():
        safe_name(n)
        if not isinstance(v,list) or len(v)!=2 or type(v[0]) is not int or v[0]<0 or v[0]>MAX or not isinstance(v[1],str) or len(v[1])!=64:raise Blocked('Invalid manifest entry')
    return m['files']

def verify(root):
    root=P(root).resolve();mf=root/'distribution-manifest.json'
    if mf.is_symlink() or not mf.is_file():raise Blocked('Missing distribution manifest')
    files=manifest_bytes(mf.read_bytes())
    for n,(size,h) in files.items():
        p=root/n
        if not p.resolve().is_relative_to(root) or not p.is_file() or any(x.is_symlink() for x in [p,*p.parents] if x!=root and root in x.parents):raise Blocked('Missing or unsafe file: '+n)
        if p.stat().st_size!=size or sha(p.read_bytes())!=h:raise Blocked('File checksum mismatch: '+n)
    # Reject extra executable files in the source tree (venv and caches are not source).
    expected=set(files)|{'distribution-manifest.json'}
    for p in root.rglob('*'):
        n=p.relative_to(root).as_posix();parts=pathlib.PurePosixPath(n).parts
        if parts[0]=='.venv' or '__pycache__' in parts:continue
        if p.is_symlink():raise Blocked('Unexpected symlink: '+n)
        if p.is_file() and n not in expected and p.suffix.lower() in ('.py','.pyc','.pyd','.so','.dll','.exe','.pth'):raise Blocked('Unexpected executable: '+n)
    return len(files)

class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urllib.parse.urlsplit(newurl)
        if u.scheme!='https' or u.hostname not in {'github.com','release-assets.githubusercontent.com','objects.githubusercontent.com'} or u.username or u.password or u.port not in (None,443):raise Blocked('Unapproved download redirect')
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def fetch():
    opener=urllib.request.build_opener(SafeRedirect())
    try:
        with opener.open(urllib.request.Request(RELEASE_URL,headers={'User-Agent':'DAT-Runtime-Bootstrap/3.1.2'}),timeout=30) as r:
            raw=r.read(MAX+1)
    except Exception as e:raise Blocked('GitHub download unavailable: '+type(e).__name__) from e
    if len(raw)>MAX:raise Blocked('Download exceeds size limit')
    if sha(raw)!=ARCHIVE_SHA:raise Blocked('Release ZIP SHA-256 mismatch')
    return raw

def extract(raw,root):
    import io
    if sha(raw)!=ARCHIVE_SHA:raise Blocked('Release ZIP SHA-256 mismatch')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        members={};total=0
        for i in z.infolist():
            n=safe_name(i.filename)
            if i.is_dir() or n in members or stat.S_ISLNK(i.external_attr>>16):raise Blocked('Unsafe or duplicate archive member')
            total+=i.file_size
            if total>MAX or len(members)>=500:raise Blocked('Archive exceeds limits')
            members[n]=i
        if 'distribution-manifest.json' not in members:raise Blocked('Missing distribution manifest')
        mf=z.read('distribution-manifest.json');files=manifest_bytes(mf)
        if set(members)!=set(files)|{'distribution-manifest.json'}:raise Blocked('Archive member list mismatch')
        for n,(size,h) in files.items():
            if members[n].file_size!=size:raise Blocked('Archive size mismatch: '+n)
            data=z.read(n)
            if sha(data)!=h:raise Blocked('Archive file checksum mismatch: '+n)
            dest=root/n;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        (root/'distribution-manifest.json').write_bytes(mf)
    return verify(root)

def acquire(cache,archive=None):
    cache=P(cache).expanduser().resolve();cache.mkdir(parents=True,exist_ok=True)
    target=cache/('runtime-'+VERSION+'-'+ARCHIVE_SHA[:12])
    if target.exists():return target,verify(target),'verified_cache'
    with tempfile.TemporaryDirectory(prefix='dat-bootstrap-',dir=cache) as temp:
        temp=P(temp);root=temp/'runtime';root.mkdir()
        raw=P(archive).read_bytes() if archive else fetch()
        if len(raw)>MAX:raise Blocked('Archive exceeds size limit')
        count=extract(raw,root)
        if target.exists():return target,verify(target),'verified_cache'
        root.rename(target)
    return target,count,'local_archive' if archive else 'github_release'

def main():
    p=argparse.ArgumentParser();p.add_argument('--cache',required=True);p.add_argument('--archive');p.add_argument('--install-deps',action='store_true');p.add_argument('--verify-only',action='store_true');a=p.parse_args()
    if a.install_deps and a.verify_only:p.error('Select one mode')
    try:
        root,count,source=acquire(a.cache,a.archive)
        result={'status':'VERIFIED','runtime_version':VERSION,'package':str(root),'files_verified':count,'source':source,'zip_sha256':ARCHIVE_SHA}
        if not a.verify_only:
            args=[sys.executable,'-E','-X','utf8',str(root/'install.py')]+(['--install-deps'] if a.install_deps else [])
            r=subprocess.run(args,cwd=root,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=600)
            result['installer_exit']=r.returncode;result['installer_log']=r.stdout[-12000:];result['installer_error']=r.stderr[-2000:];result['status']='PASS' if r.returncode==0 else 'BLOCKED'
            result['python']=str(root/'.venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')) if a.install_deps else sys.executable
        print(json.dumps(result,ensure_ascii=False));return 2 if result['status']=='BLOCKED' else 0
    except Exception as e:print(json.dumps({'status':'BLOCKED','reason':str(e),'runtime_version':VERSION},ensure_ascii=False));return 2
if __name__=='__main__':raise SystemExit(main())
