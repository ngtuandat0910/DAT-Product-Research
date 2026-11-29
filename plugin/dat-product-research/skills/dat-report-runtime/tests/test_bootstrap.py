import hashlib, io, json, pathlib, sys, tempfile, unittest, zipfile
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import dat_bootstrap as b
class TestBootstrap(unittest.TestCase):
 def fixture(self,extra=None,corrupt=False):
  data=b'print("test only")\n'; m=json.dumps({'version':'3.1.1','files':{'install.py':[len(data),hashlib.sha256(data).hexdigest()]}}).encode(); out=io.BytesIO()
  with zipfile.ZipFile(out,'w') as z:
   z.writestr('distribution-manifest.json',m);z.writestr('install.py',b'X'*len(data) if corrupt else data)
   if extra:z.writestr(extra,'bad')
  raw=out.getvalue();return raw,b.sha(raw),b.sha(m)
 def test_extract_and_cache(self):
  raw,h,m=self.fixture()
  with tempfile.TemporaryDirectory() as t,patch.object(b,'ARCHIVE_SHA',h),patch.object(b,'MANIFEST_SHA',m),patch.object(b,'fetch',return_value=raw) as f:
   p,n,s=b.acquire(t);self.assertEqual((n,s),(1,'github_release'));self.assertEqual(b.acquire(t)[2],'verified_cache');self.assertEqual(f.call_count,1)
   (p/'install.py').write_text('changed');self.assertRaises(b.Blocked,b.acquire,t)
 def test_wrong_archive_sha(self):
  raw,h,m=self.fixture()
  with tempfile.TemporaryDirectory() as t,patch.object(b,'MANIFEST_SHA',m):self.assertRaises(b.Blocked,b.extract,raw,pathlib.Path(t))
 def test_manifest_sha(self):
  raw,h,m=self.fixture()
  with tempfile.TemporaryDirectory() as t,patch.object(b,'ARCHIVE_SHA',h):self.assertRaises(b.Blocked,b.extract,raw,pathlib.Path(t))
 def test_traversal(self):
  raw,h,m=self.fixture('../escape.py')
  with tempfile.TemporaryDirectory() as t,patch.object(b,'ARCHIVE_SHA',h),patch.object(b,'MANIFEST_SHA',m):self.assertRaises(b.Blocked,b.extract,raw,pathlib.Path(t))
 def test_unexpected_file(self):
  raw,h,m=self.fixture('extra.py')
  with tempfile.TemporaryDirectory() as t,patch.object(b,'ARCHIVE_SHA',h),patch.object(b,'MANIFEST_SHA',m):self.assertRaises(b.Blocked,b.extract,raw,pathlib.Path(t))
 def test_corrupt_content(self):
  raw,h,m=self.fixture(corrupt=True)
  with tempfile.TemporaryDirectory() as t,patch.object(b,'ARCHIVE_SHA',h),patch.object(b,'MANIFEST_SHA',m):self.assertRaises(b.Blocked,b.extract,raw,pathlib.Path(t))
 def test_network_failure(self):
  with tempfile.TemporaryDirectory() as t,patch.object(b,'fetch',side_effect=b.Blocked('network unavailable')):self.assertRaises(b.Blocked,b.acquire,t)
if __name__=='__main__':unittest.main(verbosity=2)
