"""HTML-first DAT poster renderer. Structural checks are not engineering approval."""
import argparse, base64, hashlib, html, io, json, math, re
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
CSS=(ROOT/'assets/master-v3.css').read_text(encoding='utf-8')
E=lambda x:html.escape(str(x),quote=True)
ROLES={'vfd':{'main_device','dat_logo'},'servo':{'main_device','dat_logo','motor'},'plc':{'main_device','dat_logo'},'hmi':{'main_device','dat_logo'},'other':{'main_device','dat_logo'}}
COLOR={'power_in':'#c3272b','power_out':'#e58919','pe':'#238a42','digital':'#2262aa','analog':'#8c3ba3','common':'#252525','communication':'#6e7680','dc':'#86512c'}

def render(d,base,root=ROOT):
    base=Path(base).resolve(); sources=d['sources']; assets=d['assets']; profile=d['profile']; mode=d['mode']; model=d['model']; scope=d['scope']
    def need(ok,msg):
        if not ok: raise ValueError(msg)
    need(profile in ROLES and mode in ('wiring','configuration','functional'),'Invalid profile/mode')
    need(bool(model.strip() and scope.strip()),'Model/scope required')
    def evidence(obj):
        ids=obj.get('sources',[]);need(isinstance(ids,list) and bool(ids),'Missing sources')
        for k in ids:
            need(k in sources and all(str(sources[k].get(f,'')).strip() for f in ('document','locator')),'Invalid source '+str(k))
        return ' '.join(ids)
    def ref(obj):
        ids=evidence(obj);return '<a class="ref" href="#sources" title="'+E(ids)+'">['+E(ids)+']</a>'
    required=ROLES[profile]|set(d['required_roles'])
    if profile=='vfd' and mode=='wiring':required.add('control_terminal_layout')
    if profile=='vfd' and d.get('application')=='pid':required.update(('motor','sensor'))
    if profile=='vfd' and d.get('application')=='motor_control':required.update(('motor','power_supply'))
    byrole={a['role'] for a in assets.values()};need(required<=byrole,'Missing assets: '+str(sorted(required-byrole)))
    logo=(root/'assets/DAT_OFFICIAL_LOGO.png').resolve(); need(logo.is_file(),'Original DAT logo unavailable')
    registry_path=root/'assets/template-library.json'
    templates={}; template_hashes={}; illustration_ids=set()
    if registry_path.is_file():
        for item in json.loads(registry_path.read_text(encoding='utf-8'))['assets']:
            tp=(root/'assets'/item['file']).resolve()
            need(tp.is_relative_to((root/'assets/templates').resolve()),'Invalid template registry path')
            need(tp.is_file() and hashlib.sha256(tp.read_bytes()).hexdigest()==item['sha256'],'Template checksum mismatch: '+item['file'])
            templates[tp]=item; template_hashes[item['sha256']]=item
    used=set(); uris={}; sizes={}
    for k,a in assets.items():
        evidence(a);need(a.get('status')=='VERIFIED_AVAILABLE','Asset not verified: '+k)
        need(a.get('origin') in ('USER_DOCUMENT','MANUFACTURER_DOCUMENT','ORIGINAL','GENERATED_REFERENCE'),'Invalid origin '+k)
        p=(base/a['path']).resolve();need(p.is_relative_to(base) or p==logo or p in templates,'Asset outside working directory')
        template=template_hashes.get(hashlib.sha256(p.read_bytes()).hexdigest()) if template_hashes else None
        if template:
            need(template['role']!='dat_logo_reference','Use original transparent DAT logo, not black reference')
            need(a['role']==template['role'] and a['origin'] in ('ORIGINAL','USER_DOCUMENT') and bool(a.get('illustration_label','').strip()),'Template role/origin/illustration label required')
            illustration_ids.add(k)
        if a['role']=='dat_logo':need(hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(logo.read_bytes()).digest(),'Incorrect DAT logo')
        if a['role']=='control_terminal_layout':
            need(a['origin'] in ('USER_DOCUMENT','MANUFACTURER_DOCUMENT') and bool(a.get('applicability','').strip()),'Original terminal layout and applicability required')
        if a['origin']=='GENERATED_REFERENCE':need(a['role'] not in ('dat_logo','manufacturer_logo','control_terminal_layout','nameplate','keypad') and bool(a.get('illustration_label','').strip()),'Invalid generated asset')
        with Image.open(p) as im:
            im.load(); need(im.width>0 and im.height>0 and any(lo!=hi for lo,hi in im.convert('RGB').getextrema()),'Blank asset '+k)
            sizes[k]=im.size; b=io.BytesIO(); im.convert('RGBA').save(b,format='PNG');uris[k]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    def pic(k,cls='',style=''):
        a=assets[k]; used.add(k); label=a.get('illustration_label','');return f'<img class="{E(cls)}" style="{E(style)}" src="{uris[k]}" alt="{E(a.get("label",a["role"]))}" data-asset="{E(k)}" title="{E(label or a.get("label",k))}'+ '">' 
    def prose(o):return E(o['text'])+' '+ref(o)
    def table(t):
        cols=t['columns']; need(bool(cols) and bool(t['rows']),'Empty table'); rows=[]
        for row in t['rows']:
            need(len(row['cells'])==len(cols),'Column count mismatch'); cells=[E(x) for x in row['cells']];cells[-1]+=' '+ref(row); rows.append('<tr>'+''.join('<td>'+x+'</td>' for x in cells)+'</tr>')
        return '<table><thead><tr>'+''.join('<th>'+E(c)+'</th>' for c in cols)+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table>'
    def box4(b,sh):
        need(len(b)==4 and all(isinstance(x,(int,float)) and math.isfinite(x) for x in b) and b[0]>=0 and b[1]>=0 and min(b[2:])>0 and b[0]+b[2]<=1000 and b[1]+b[3]<=sh,'Invalid scene box');return b
    def scene(s):
        # SVG viewBox coordinates have exact image fit and wire anchors, not CSS object-fit guesses.
        sh=s.get("height",650);need(isinstance(sh,int) and 300<=sh<=1000,"Invalid scene height");placed={}; elements=[]; terminals={}; labels=[]
        for item in s['placements']:
            k=item['asset']; pid=item['id'];need(pid not in placed,'Duplicate placement');a=assets[k];used.add(k); x,y,w,h=box4(item['box'],sh); iw,ih=sizes[k];scale=min(w/iw,h/ih); fw,fh=iw*scale,ih*scale; fx,fy=x+(w-fw)/2,y+(h-fh)/2;placed[pid]=(fx,fy,fw,fh,k)
            elements.append(f'<image x="{fx}" y="{fy}" width="{fw}" height="{fh}" href="{uris[k]}"/>')
            if item.get('label'):labels.append(f'<text x="{x+w/2}" y="{y+h+22}" text-anchor="middle">{E(item["label"])}</text>')
            if a.get('illustration_label'):labels.append(f'<text class="illustration" x="{x+w/2}" y="{y+15}" text-anchor="middle">{E(a["illustration_label"])}</text>')
        for k,t in s.get('terminals',{}).items():
            evidence(t);x,y,w,h,asset=placed[t['placement']];u,v=t['uv'];need(0<=u<=1 and 0<=v<=1,'Anchor outside image');need(assets[asset]['origin']!='GENERATED_REFERENCE' and asset not in illustration_ids,'Illustration cannot anchor physical terminal');terminals[k]=(x+w*u,y+h*v,t['net'])
        wires=[];ids=set(); connected=set()
        for w in s.get('wires',[]):
            evidence(w);need(mode=='wiring','Physical wires require wiring mode');need(w['id'] not in ids,'Duplicate wire');ids.add(w['id']);a,b=terminals[w['from']],terminals[w['to']];need(w['from']!=w['to'] and a[2]==b[2]==w['net'],'Net mismatch');need(w['kind'] in COLOR,'Unknown wire kind');points=[a[:2],*w.get('via',[]),b[:2]]
            for pt in points:need(len(pt)==2 and all(isinstance(i,(int,float)) and math.isfinite(i) for i in pt) and 0<=pt[0]<=1000 and 0<=pt[1]<=sh,'Wire outside scene')
            for p,q in zip(points,points[1:]):need(abs(p[0]-q[0])<.01 or abs(p[1]-q[1])<.01,'Wire not orthogonal')
            connected.update((w['from'],w['to']));coords=' '.join(f'{x},{y}' for x,y in points);wires.append(f'<polyline points="{coords}" fill="none" stroke="{COLOR[w["kind"]]}" stroke-width="5" stroke-linejoin="round"/>')
        for k in connected:
            x,y,_=terminals[k];wires.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#193b50"/>')
        for n in s.get('notes',[]):
            evidence(n); x,y=n['point'];need(0<=x<=1000 and 0<=y<=sh,'Note outside scene');labels.append(f'<text x="{x}" y="{y}" text-anchor="middle">{E(n["text"])}</text>')
        return '<svg class="scene" viewBox="0 0 1000 '+str(sh)+'" role="img" aria-label="'+E(s.get('title','Sơ đồ minh họa'))+'">'+''.join(elements+wires+labels)+'</svg>'
    def contents(p):
        out=[]
        for c in p:
            t=c['type']
            if t=='text':out.append('<p>'+prose(c)+'</p>')
            elif t=='table':out.append(table(c))
            elif t=='image':out.append('<figure>'+pic(c['asset'])+'<figcaption>'+E(assets[c['asset']].get('illustration_label',assets[c['asset']].get('label','')))+' '+ref(assets[c['asset']])+'</figcaption></figure>')
            elif t=='scene':out.append(scene(c))
            else:raise ValueError('Unknown block '+t)
        return ''.join(out)
    def panel(cl,title,body):return '<section class="panel '+cl+'"><h2>'+E(title)+'</h2><div class="body">'+body+'</div></section>'
    logoids=[k for k,a in assets.items() if a['role']=='dat_logo'];need(len(logoids)==1,'Exactly one DAT logo required')
    brand=pic(logoids[0]);brand+=''.join(pic(k) for k,a in assets.items() if a['role']=='manufacturer_logo')
    sections=d['sections']; panels=[]
    hero=sections['main']; need(any(x['type']=='scene' for x in hero),'Main scene required');need(any(assets[i['asset']]['role']=='main_device' and i['box'][3]>=.45*c.get('height',650) for c in hero if c['type']=='scene' for i in c['placements']),'Main device too small or missing from hero')
    panels.append(panel('main','1. '+d['titles']['main'],contents(hero)))
    cards=d['controls'];need(1<=len(cards)<=3,'Require 1–3 control cards');panels.append(panel('controls','2. '+d['titles']['controls'],'<div class="control-grid">'+''.join('<article><h3>'+E(c['title'])+'</h3>'+contents(c['blocks'])+'</article>' for c in cards)+'</div>'))
    for key,num in [('parameters',3),('support_top',4),('support_mid',5),('keypad',6)]:
        need(bool(sections[key]),'Empty panel '+key);panels.append(panel(key,str(num)+'. '+d['titles'][key],contents(sections[key])))
    steps=d['steps'];need(3<=len(steps)<=9,'Require 3–9 steps');panels.append(panel('sequence','7. '+d['titles']['sequence'],'<ol>'+''.join(f'<li><b>{i:02}</b>{prose(x)}</li>' for i,x in enumerate(steps,1))+'</ol>'))
    for key in ('legend','safety'):
        need(bool(sections[key]),'Empty '+key);panels.append(panel(key,d['titles'][key],contents(sections[key])))
    need(required<={assets[k]['role'] for k in used},'Mandatory assets not placed')
    # required terminal must be visible in the hero, not just the asset manifest
    if 'control_terminal_layout' in required:
        heroids={i['asset'] for c in hero if c['type']=='scene' for i in c['placements']}|{c['asset'] for c in hero if c['type']=='image'}
        need(any(assets[k]['role']=='control_terminal_layout' for k in heroids),'Terminal layout missing from main panel')
    appendix=contents(d.get('appendix',[]));assethtml=''.join('<li>'+E(k)+' · '+E(a['role'])+' · '+E(a['origin'])+' · '+E(a.get('applicability',''))+' '+ref(a)+'</li>' for k,a in assets.items());sourcehtml=''.join('<li><b>'+E(k)+'</b> '+E(s['document'])+' · '+E(s['locator'])+'</li>' for k,s in sources.items())
    note='DỰ THẢO – KHÔNG DÙNG THI CÔNG · Chờ kỹ sư kiểm tra và phê duyệt'
    return '<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\';"><title>'+E(model)+'</title><style>'+CSS+'</style></head><body><div class="status">'+note+'</div><main class="poster"><header><div class="brand">'+brand+'</div><div class="heading"><strong>'+E(d['heading'])+'</strong><span>'+E(model)+'</span></div><div class="scope">'+E(scope)+'</div></header>'+''.join(panels)+'</main><aside id="sources"><h2>Nguồn và phụ lục</h2>'+appendix+'<h3>Hình ảnh</h3><ul>'+assethtml+'</ul><h3>Tài liệu</h3><ul>'+sourcehtml+'</ul><p>'+note+'</p></aside></body></html>'

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();assert a.output.suffix=='.html'; result=render(json.loads(a.input.read_text(encoding='utf-8')),a.input.resolve().parent);a.output.write_text(result,encoding='utf-8')
