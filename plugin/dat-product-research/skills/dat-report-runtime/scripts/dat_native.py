#!/usr/bin/env python3
"""DAT 3.4.1 native gateway: verified component staging and isolated execution.
No network, no installs, no regenerated algorithms, no automatic approval.
"""
import argparse, base64, hashlib, importlib.util, json, os, pathlib, subprocess, sys, zlib
P=pathlib.Path
BASE='skills/dat-product-research/'
R='skills/dat-report-runtime/'
E='skills/dat-engineering-intelligence/scripts/dat_intelligence.py'
C=R+'scripts/dat_session.py'
V=BASE+'scripts/dat_engine_v22.py'
W=R+'scripts/dat_runtime.py'
LOGO=BASE+'assets/dat-logo-user-20261129.png'
LOCK=R+'references/runtime-lock.json'
PINS={
 E:'9029db9abd8557b5909f288edac6db11e434c409557d0e1b4c16d1da801dd97a',
 C:'539b18657e8365728a7d7b72ac5b42e85cfa788832947429ea6ca93f29438c33',
 V:'90413fd65a3e0f078a46f49351191a250e42d6e0c2cda9955540372f46c2eb91',
 W:'89e29f046d44a1c3cf8cff1dce60282f0d98f64d114fc434f4e4596946ab3f1c',
 BASE+'scripts/dat_engine.py':'a1cedc1388fd6f4543b218ed89ac69fa0ead20bdb530659ce50d03186c6d870c',
 BASE+'scripts/stability.py':'5c5482946f61844442b7720aff902fa57add9b8d9c699fd6e23025014973c247',
 BASE+'scripts/requirements.txt':'452f316b220018c9b1d359d5918051de574ca11f44fa64218da0986c89f74024',
 BASE+'references/report-schema.json':'84d50c6c428db88274384990dd5b497fab79ec34ec93fe2d9c477c2cb8685050',
 BASE+'references/detail-fields.json':'8084887ea55c97f41ef2ba4c3ef989bbbe8e89d92ae731938e51a6ea3fc30a50',
 BASE+'references/sections.json':'0bef28d39a0f81f46a98ff41364d18e8b325260e6d157ea569034223a17783b2',
 LOGO:'0837f3d51e6d695337558b608ef53ff1193f723aa4a02959e70b62bb0dba4fa5',
 LOCK:'ec0e4c56752ebda60d030c0cece1b4fce5dc845279b32e2ade95f4d4af3ea8ca',
}
VALIDATION=(V,BASE+'scripts/dat_engine.py',BASE+'scripts/stability.py',BASE+'references/report-schema.json',BASE+'references/detail-fields.json',BASE+'references/sections.json')
REPORT=VALIDATION+(W,LOCK,LOGO,BASE+'scripts/requirements.txt')
GROUPS={'engineering':(E,),'coverage':(C,),'validation':VALIDATION,'report':REPORT,'logo':(LOGO,)}
TRANSFER_GROUPS={'validation':VALIDATION,'report-extra':REPORT[len(VALIDATION):]+(C,)}
LIMIT=2*1024*1024

def sha(b):return hashlib.sha256(b).hexdigest()
def safe(root,name):
    if name not in PINS:raise ValueError('RESOURCE_NOT_ALLOWLISTED: '+name)
    root=P(root).resolve();p=root/name
    if not p.resolve().is_relative_to(root) or any(q.is_symlink() for q in (p,*p.parents) if q!=root and root in q.parents):raise ValueError('UNSAFE_RESOURCE: '+name)
    return p

def verified(root,name):
    p=safe(root,name)
    if not p.is_file() or p.stat().st_size>LIMIT:raise ValueError('RESOURCE_MISSING: '+name)
    if sha(p.read_bytes())!=PINS[name]:raise ValueError('HASH_MISMATCH: '+name)
    return p

def decode_capsule(raw):
    if len(raw)>LIMIT:raise ValueError('RESOURCE_TOO_LARGE')
    decoder=zlib.decompressobj()
    try:data=decoder.decompress(base64.b64decode(raw.strip(),validate=True),LIMIT+1)
    except zlib.error as exc:raise ValueError('INVALID_CAPSULE_COMPRESSION') from exc
    if len(data)>LIMIT or not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
        raise ValueError('INVALID_OR_OVERSIZED_CAPSULE')
    return data

def stage(root,name,raw,encoding='bytes'):
    p=safe(root,name)
    if len(raw)>LIMIT:raise ValueError('RESOURCE_TOO_LARGE')
    if encoding=='zlib-base64':
        raw=decode_capsule(raw)
    elif encoding not in ('text','bytes'):raise ValueError('UNKNOWN_ENCODING')
    candidates=[raw]
    if encoding=='text':
        normalized=raw.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
        for val in (normalized,normalized.rstrip(b'\n'),normalized.rstrip(b'\n')+b'\n'):
            candidates.extend((val,val.replace(b'\n',b'\r\n')))
    match=next((b for b in candidates if sha(b)==PINS[name]),None)
    if match is None:raise ValueError('HASH_MISMATCH: '+name)
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():verified(root,name)
    else:
        with p.open('xb') as f:f.write(match)
    return {'status':'STAGED_VERIFIED','resource':name,'sha256':sha(match),'bytes':len(match)}

def stage_group(root,group,parts):
    if not parts or any(part.stat().st_size>LIMIT for part in parts) or sum(part.stat().st_size for part in parts)>LIMIT:
        raise ValueError('INVALID_GROUP_PARTS')
    payload=json.loads(decode_capsule(b''.join(part.read_bytes().strip() for part in parts)))
    names=TRANSFER_GROUPS[group]
    if not isinstance(payload,dict) or set(payload)!=set(names):
        raise ValueError('GROUP_RESOURCE_SET_MISMATCH')
    resources={}
    for name in names:
        encoded=payload[name]
        if not isinstance(encoded,str):raise ValueError('INVALID_GROUP_RESOURCE: '+name)
        data=base64.b64decode(encoded,validate=True) if name==LOGO else encoded.encode('utf-8')
        path=safe(root,name)
        if len(data)>LIMIT or sha(data)!=PINS[name]:raise ValueError('HASH_MISMATCH: '+name)
        if path.exists():verified(root,name)
        resources[name]=data
    return {'status':'GROUP_STAGED_VERIFIED','group':group,
            'resources':[stage(root,name,data) for name,data in resources.items()]}

def readiness(root,group,require_coverage=False):
    issues=[]
    names=GROUPS[group]+((C,) if group=='report' and require_coverage else ())
    for n in names:
        try:verified(root,n)
        except (ValueError,OSError) as e:issues.append(str(e))
    if sys.version_info<(3,10):issues.append('PYTHON_3_10_REQUIRED')
    deps={'validation':('jsonschema',),'report':('jsonschema','reportlab','fitz','PIL','openpyxl')}.get(group,())
    for d in deps:
        if importlib.util.find_spec(d) is None:issues.append('DEPENDENCY_MISSING: '+d)
    return {'status':'BLOCKED' if issues else 'READY','issues':issues,'note':'Resource readiness only; not technical approval.'}

def load(p):
    p=P(p)
    if p.stat().st_size>32*1024*1024:raise ValueError('INPUT_TOO_LARGE')
    return json.loads(p.read_text(encoding='utf-8'))
def dump(p,obj):
    with P(p).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
def invoke(root,script,args,out,timeout=180):
    scriptpath=verified(root,script)
    r=subprocess.run([sys.executable,'-E','-s','-X','utf8',str(scriptpath),*map(str,args)],cwd=P(root).resolve(),capture_output=True,encoding='utf-8',errors='replace',timeout=timeout)
    (out/'stdout.log').write_text(r.stdout,encoding='utf-8');(out/'stderr.log').write_text(r.stderr,encoding='utf-8')
    try:obj=json.loads(r.stdout)
    except ValueError:obj=None
    return {'exit_code':r.returncode,'output':obj,'script_sha256':PINS[script]}
def coverage(root,report,inventory):
    verified(root,C)
    spec=importlib.util.spec_from_file_location('dat_verified_coverage',safe(root,C));mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod.inventory(load(report),load(inventory) if inventory else {})

def run(root,group,out,mode=None,request=None,records=None,report=None,inventory=None,excel=False):
    root=P(root).resolve();out=P(out).resolve();out.mkdir(exist_ok=False,parents=False)
    result={'version':'3.4.1','component':group,'status':'BLOCKED','approval':'NOT_A_REPLACEMENT_APPROVAL','readiness':readiness(root,group)}
    try:
        if result['readiness']['status']!='READY':raise ValueError('PREREQUISITES_BLOCKED')
        if group=='engineering':
            if mode not in ('normalize','compare','screen','match') or not request:raise ValueError('ENGINEERING_REQUEST_REQUIRED')
            args=[mode,P(request).resolve(),'--out',out/'result.json']
            if mode!='normalize':
                if not records:raise ValueError('RECORDS_REQUIRED')
                args+=['--records',P(records).resolve()]
            r=invoke(root,E,args,out);result['execution']=r
            if r['exit_code']==0 and (out/'result.json').is_file():
                result.update(status='EXECUTED_NOT_APPROVED',result_sha256=sha((out/'result.json').read_bytes()),result=load(out/'result.json'))
            else:result.update(status='ENGINE_REJECTED',reason='SEE_CURRENT_LOG')
        elif group=='coverage':
            if not report:raise ValueError('REPORT_REQUIRED')
            c=coverage(root,report,inventory);result.update(status=c['status'],result=c)
        elif group=='validation':
            if not report:raise ValueError('REPORT_REQUIRED')
            r=invoke(root,V,['validate',P(report).resolve()],out);result['execution']=r
            obj=r['output'];valid=isinstance(obj,dict) and obj.get('valid') is True
            if valid and r['exit_code']==0:result['status']='VALID_WITH_GAPS' if obj.get('missing') else 'VALID_STRUCTURAL'
            elif isinstance(obj,dict) and obj.get('valid') is False:result['status']='INVALID_DATA'
            else:result['status']='VALIDATOR_ERROR'
        elif group=='report':
            if not report:raise ValueError('REPORT_REQUIRED')
            doc=load(report)
            if doc.get('state')=='COMPLETE' or any(d.get('classification')=='DIRECT' for d in doc.get('decisions',[])):
                result['readiness']=readiness(root,group,require_coverage=True)
                if result['readiness']['status']!='READY':raise ValueError('COVERAGE_PREREQUISITES_BLOCKED')
                c=coverage(root,report,inventory);result['coverage']=c
                if c['status'] not in ('PASS_DECLARED_COVERAGE','NOT_APPLICABLE'):raise ValueError('COVERAGE_INCOMPLETE')
            args=['prepare','--package',root,'--data',P(report).resolve(),'--out',out/'report-run']
            if excel:args+=['--excel']
            r=invoke(root,W,args,out,timeout=900);result['execution']=r
            obj=r['output'];pdf=out/'report-run/DAT_report_REVIEW.pdf'
            if r['exit_code']==0 and isinstance(obj,dict) and obj.get('status')=='PENDING_VISUAL_REVIEW' and pdf.is_file() and pdf.stat().st_size:
                result.update(status='PENDING_VISUAL_REVIEW',pdf_sha256=sha(pdf.read_bytes()),pdf=str(pdf))
            else:result['reason']='CANONICAL_PREPARE_BLOCKED_SEE_LOG'
        else:raise ValueError('UNSUPPORTED_RUN_COMPONENT')
    except (ValueError,OSError,KeyError,TypeError,AttributeError,subprocess.TimeoutExpired) as e:result['reason']=str(e)
    dump(out/'native-result.json',result);return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',required=True);s=p.add_subparsers(dest='command',required=True)
    a=s.add_parser('stage');a.add_argument('--resource',required=True,choices=tuple(PINS));a.add_argument('--input',required=True);a.add_argument('--encoding',choices=['bytes','text','zlib-base64'],default='bytes')
    a=s.add_parser('stage-group');a.add_argument('--group',required=True,choices=tuple(TRANSFER_GROUPS));a.add_argument('--parts',required=True,nargs='+',type=P)
    s.add_parser('diagnose');a=s.add_parser('run');a.add_argument('--component',required=True,choices=['engineering','coverage','validation','report']);a.add_argument('--out',required=True);a.add_argument('--mode');a.add_argument('--request');a.add_argument('--records');a.add_argument('--report');a.add_argument('--inventory');a.add_argument('--excel',action='store_true')
    a=p.parse_args();root=P(a.root).resolve()
    try:
        if a.command=='stage':
            f=P(a.input)
            if f.stat().st_size>LIMIT:raise ValueError('RESOURCE_TOO_LARGE')
            r=stage(root,a.resource,f.read_bytes(),a.encoding)
        elif a.command=='stage-group':r=stage_group(root,a.group,a.parts)
        elif a.command=='diagnose':r={'version':'3.4.1','python':sys.version,'components':{**{g:readiness(root,g) for g in GROUPS},'report_with_coverage':readiness(root,'report',require_coverage=True)}}
        else:r=run(root,a.component,a.out,a.mode,a.request,a.records,a.report,a.inventory,a.excel)
        print(json.dumps(r,ensure_ascii=False,indent=2));return 1 if r.get('status') in ('BLOCKED','ENGINE_REJECTED','INVALID_DATA','VALIDATOR_ERROR') else 0
    except (ValueError,OSError) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)},ensure_ascii=False));return 1
if __name__=='__main__':raise SystemExit(main())
