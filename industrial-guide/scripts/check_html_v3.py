"""Offline browser QA; checks layout, never certifies electrical data."""
import argparse,json,hashlib,os,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

def check(path,preview=None):
    path=Path(path).resolve(); failures=[];requests=[]
    with sync_playwright() as p:
        executable=os.environ.get('DAT_CHROMIUM') or shutil.which('chromium') or shutil.which('google-chrome')
        browser=p.chromium.launch(executable_path=executable or None,args=['--no-sandbox'])
        context=browser.new_context(viewport={'width':1600,'height':1100},offline=True)
        page=context.new_page();page.on('pageerror',lambda e:failures.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
        page.set_content(path.read_text(encoding='utf-8'),wait_until='load');page.evaluate('document.fonts.ready');
        failures+=page.evaluate('''() => {const out=[];const poster=document.querySelector('.poster');if(!poster||poster.offsetWidth!==1536||poster.offsetHeight!==1024)out.push('Wrong poster dimensions');for(const p of document.querySelectorAll('.panel,.body,.control-grid article,.heading,.scope,ol li')){if(p.scrollHeight>p.clientHeight+2||p.scrollWidth>p.clientWidth+2)out.push('Overflow: '+p.className+' '+p.textContent.slice(0,45));}for(const img of document.images){if(!img.complete||!img.naturalWidth||!img.src.startsWith('data:image/'))out.push('Bad image: '+img.alt);}for(const svg of document.querySelectorAll('.scene')){const v=svg.viewBox.baseVal;for(const el of svg.querySelectorAll('image,text,polyline,circle')){const b=el.getBBox();if(b.x<-.5||b.y<-.5||b.x+b.width>v.width+.5||b.y+b.height>v.height+.5)out.push('SVG item outside scene: '+el.tagName+' '+el.textContent);}}return out;}''')
        if preview:page.locator('.poster').screenshot(path=str(preview))
        browser.close()
    if requests:failures.append('External network requests detected')
    return {'status':'FAIL' if failures else 'PASS','errors':failures,'html_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'visual_review':'REQUIRED','technical_review':'REQUIRED'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('html',type=Path);p.add_argument('--preview',type=Path);a=p.parse_args();r=check(a.html,a.preview);a.html.with_suffix('.qc.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps(r,ensure_ascii=False));raise SystemExit(r['status']!='PASS')
