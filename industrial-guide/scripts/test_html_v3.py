"""Synthetic software regression only; not a real guide."""
import copy,tempfile,unittest,json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
from render_html_v3 import render
from check_html_v3 import check
class T(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.p=Path(self.tmp.name);(self.p/'assets').mkdir()
  im=Image.new('RGB',(200,300),'#dbe5ea');ImageDraw.Draw(im).rectangle((15,15,185,285),outline='navy',width=5);im.save(self.p/'assets/DAT_OFFICIAL_LOGO.png');im.save(self.p/'test.png')
  src=['S']; roles=['dat_logo','main_device','control_terminal_layout','motor','power_supply'];a={k:{'role':k,'path':'assets/DAT_OFFICIAL_LOGO.png' if k=='dat_logo' else 'test.png','origin':'USER_DOCUMENT','applicability':'fixture','sources':src,'status':'VERIFIED_AVAILABLE'} for k in roles};text={'type':'text','text':'Dữ liệu kiểm thử – không dùng thi công.','sources':src};scene={'type':'scene','placements':[{'id':k,'asset':k,'box':b} for k,b in [('main_device',[250,20,450,510]),('control_terminal_layout',[720,260,260,300]),('motor',[20,20,180,200]),('power_supply',[20,300,180,200])]]};titles={k:k for k in ['main','controls','parameters','support_top','support_mid','keypad','sequence','legend','safety']};self.d={'profile':'vfd','mode':'wiring','application':'motor_control','model':'TEST','scope':'Fixture only','heading':'KIỂM THỬ PHẦN MỀM','required_roles':[],'sources':{'S':{'document':'Fixture','locator':'Synthetic'}},'assets':a,'titles':titles,'sections':{k:[copy.deepcopy(text)] for k in titles},'controls':[{'title':'Kiểm thử','blocks':[text]}],'steps':[text]*3};self.d['sections']['main']=[scene];self.d['sections']['parameters']=[{'type':'table','columns':['Mục','Nội dung'],'rows':[{'cells':['A','Kiểm thử'],'sources':src}]}]
 def tearDown(self):self.tmp.cleanup()
 def html(self):return render(self.d,self.p,self.p)
 def test_browser(self):
  f=self.p/'test.html';f.write_text(self.html());self.assertEqual(check(f)['errors'],[])
 def test_overflow(self):
  self.d['sections']['support_top'][0]['text']='Dài '*5000;f=self.p/'test.html';f.write_text(self.html());self.assertEqual(check(f)['status'],'FAIL')
 def test_missing_terminal(self):
  del self.d['assets']['control_terminal_layout'];self.assertRaises(ValueError,self.html)
 def test_generated_terminal(self):
  self.d['assets']['control_terminal_layout']['origin']='GENERATED_REFERENCE';self.assertRaises(ValueError,self.html)
 def test_not_placed(self):
  self.d['sections']['main'][0]['placements'].pop();self.assertRaises(ValueError,self.html)
 def test_draft(self):
  self.d['draft']=False;self.assertIn('KHÔNG DÙNG THI CÔNG',self.html())
 def test_source(self):
  self.d['sections']['parameters'][0]['rows'][0]['sources']=[];self.assertRaises(ValueError,self.html)
 def test_injection(self):
  self.d['heading']='<script>alert(1)</script>';self.assertNotIn('<script>',self.html())
 def test_net(self):
  s=self.d['sections']['main'][0];s['terminals']={'a':{'placement':'main_device','uv':[.5,.5],'net':'1','sources':['S']},'b':{'placement':'motor','uv':[.5,.5],'net':'2','sources':['S']}};s['wires']=[{'id':'w','from':'a','to':'b','net':'1','kind':'power_in','sources':['S']}];self.assertRaises(ValueError,self.html)
 def add_template(self):
  directory=self.p/'assets/templates';directory.mkdir();pic=directory/'button.png';Image.new('RGB',(50,50),'green').save(pic);im=Image.open(pic);ImageDraw.Draw(im).rectangle((5,5,30,30),fill='white');im.save(pic)
  (self.p/'assets/template-library.json').write_text(json.dumps({'assets':[{'file':'templates/button.png','role':'pushbutton','sha256':hashlib.sha256(pic.read_bytes()).hexdigest()}]}))
  self.d['assets']['button']={'role':'pushbutton','path':str(pic),'origin':'USER_DOCUMENT','status':'VERIFIED_AVAILABLE','sources':['S'],'illustration_label':'Ảnh minh họa'}
  self.d['controls'][0]['blocks'].append({'type':'image','asset':'button'})
  return pic
 def test_library_image(self):
  self.add_template();self.assertIn('data-asset="button"',self.html())
 def test_library_label(self):
  self.add_template();del self.d['assets']['button']['illustration_label'];self.assertRaises(ValueError,self.html)
 def test_library_anchor(self):
  self.add_template();s=self.d['sections']['main'][0];s['placements'].append({'id':'button','asset':'button','box':[10,10,50,50]});s['terminals']={'a':{'placement':'button','uv':[.5,.5],'net':'1','sources':['S']}};self.assertRaises(ValueError,self.html)
 def test_library_checksum(self):
  pic=self.add_template();pic.write_bytes(b'changed');self.assertRaises(ValueError,self.html)
if __name__=='__main__':unittest.main(verbosity=2)
