"""V3.4 isolated native staging smoke tests. Fixtures only, not host acceptance."""
import base64,importlib.util,json,pathlib,tempfile,unittest,zlib
import test_runtime
P=pathlib.Path
HERE=P(__file__).resolve().parent.parent
sp=importlib.util.spec_from_file_location('dat_native',HERE/'scripts/dat_native.py');n=importlib.util.module_from_spec(sp);sp.loader.exec_module(n)
CAP=(HERE/'references/native-engineering.b64.txt').read_bytes()
class TestNative(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);self.p=P(self.t.name);self.root=self.p/'staged'
    def install(self):return n.stage(self.root,n.E,CAP,'zlib-base64')
    def data(self,name,obj):p=self.p/name;p.write_text(json.dumps(obj),encoding='utf-8');return p
    def test_exact_original_and_independent_ready(self):
        self.assertEqual(self.install()['sha256'],n.PINS[n.E]);self.assertEqual(n.readiness(self.root,'engineering')['status'],'READY');self.assertEqual(n.readiness(self.root,'report')['status'],'BLOCKED')
    def test_normalize_real_engine(self):
        self.install();r=n.run(self.root,'engineering',self.p/'out','normalize',self.data('rq.json',{'value':'22','unit':'kW','field_id':'rated_power'}));self.assertEqual(r['status'],'EXECUTED_NOT_APPROVED');self.assertEqual(r['result']['value'],'22000');self.assertEqual(r['result']['status'],'NORMALIZED_NOT_VERIFIED')
    def test_reject_invalid_unit(self):
        self.install();r=n.run(self.root,'engineering',self.p/'out','normalize',self.data('rq.json',{'value':'22','unit':'HP','field_id':'rated_power'}));self.assertEqual(r['status'],'ENGINE_REJECTED');self.assertFalse((self.p/'out/result.json').exists())
    def test_compare_no_evidence_returns_unknown(self):
        self.install();a={'manufacturer':'Synthetic A','category':'VFD','series':'test series','sku':'TEST-A','revision_context':'test','region':'TEST','duty':'HD','voltage_class':'400 V','frame':'F1'};b=dict(a,manufacturer='Synthetic B',sku='TEST-B');rq=self.data('rq.json',{'a':a,'b':b,'fields':[{'field_id':'output_current','condition':'test nominal'}]});recs=self.data('records.json',{'records':[]});r=n.run(self.root,'engineering',self.p/'out','compare',rq,recs);self.assertEqual(r['status'],'EXECUTED_NOT_APPROVED');self.assertIn('UNKNOWN',json.dumps(r['result']));self.assertNotIn('CALCULATED',json.dumps(r['result']))
    def test_normalized_text_restores_exact_bytes(self):
        self.install();b=n.verified(self.root,n.E).read_bytes();other=self.p/'second';r=n.stage(other,n.E,b.replace(b'\r\n',b'\n').rstrip(b'\n'),'text');self.assertEqual(r['sha256'],n.PINS[n.E])
    def test_modified_resource_rejected(self):
        self.install();p=n.verified(self.root,n.E);p.write_bytes(p.read_bytes()+b'#tampered');self.assertEqual(n.readiness(self.root,'engineering')['status'],'BLOCKED');self.assertRaises(ValueError,n.stage,self.p/'other',n.E,b'fake','text')
    def test_missing_validator_is_not_pass(self):
        r=n.run(self.root,'validation',self.p/'out',report=self.data('report.json',{}));self.assertEqual(r['status'],'BLOCKED');self.assertNotIn('execution',r)
    def test_missing_coverage_blocks(self):
        r=n.run(self.root,'coverage',self.p/'out',report=self.data('report.json',{}));self.assertEqual(r['status'],'BLOCKED')
    def test_existing_output_not_reused(self):
        self.install();out=self.p/'out';out.mkdir();self.assertRaises(FileExistsError,n.run,self.root,'engineering',out,'normalize',self.data('rq.json',{}))
    def test_path_traversal_rejected(self):
        self.assertRaises(ValueError,n.stage,self.root,'../bad.py',b'bad')
    def test_oversized_capsule_rejected(self):
        import base64
        self.assertRaises(ValueError,n.stage,self.root,n.E,base64.b64encode(zlib.compress(b'x'*(n.LIMIT+1))),'zlib-base64')
    def transfer(self, group):
        package=HERE.parents[1]
        lock=json.loads((HERE/'references/native-lock.json').read_bytes())
        parts=[]
        for item in lock['transfer_groups'][group]['parts']:
            path=package/item['path']
            self.assertEqual(path.stat().st_size,item['bytes'])
            self.assertEqual(n.sha(path.read_bytes()),item['sha256'])
            parts.append(path)
        return parts

    def test_corrupted_group_does_not_stage_resources(self):
        parts=self.transfer('validation')
        payload=json.loads(n.decode_capsule(b''.join(part.read_bytes() for part in parts)))
        payload[n.V]+='\n# modified'
        modified=self.p/'modified.txt'
        modified.write_bytes(base64.b64encode(zlib.compress(json.dumps(payload).encode())))
        with self.assertRaisesRegex(ValueError,'HASH_MISMATCH'):
            n.stage_group(self.root,'validation',[modified])
        self.assertFalse(self.root.exists())

    def test_invalid_compression_is_structured_error(self):
        with self.assertRaisesRegex(ValueError,'INVALID_CAPSULE_COMPRESSION'):
            n.decode_capsule(base64.b64encode(b'invalid stream'))

    def test_canonical_validator_and_branded_report_from_text_groups(self):
        fixture=test_runtime.RuntimeTests
        fixture.setUpClass()
        self.addCleanup(fixture.tearDownClass)
        n.stage_group(self.root,'validation',self.transfer('validation'))
        valid=n.run(self.root,'validation',self.p/'validate',report=fixture.data)
        self.assertIn(valid['status'],('VALID_STRUCTURAL','VALID_WITH_GAPS'))
        self.assertEqual(valid['execution']['exit_code'],0)
        self.assertFalse((self.root/n.LOGO).exists())
        invalid=n.run(self.root,'validation',self.p/'invalid',report=self.data('invalid.json',{}))
        self.assertEqual(invalid['status'],'INVALID_DATA')
        extra=self.transfer('report-extra')
        n.stage_group(self.root,'report-extra',extra)
        n.stage_group(self.root,'report-extra',extra)
        report=n.run(self.root,'report',self.p/'render',report=fixture.data,excel=True)
        self.assertEqual(report['status'],'PENDING_VISUAL_REVIEW',report)
        run=self.p/'render/report-run'
        logs=n.load(run/'engine-log.json')
        self.assertEqual(logs['preflight']['logo_sha256'],n.PINS[n.LOGO])
        self.assertTrue(logs['check_pdf']['valid'])
        self.assertTrue((run/'DAT_data.xlsx').is_file())
        self.assertTrue(list((run/'previews').glob('*.png')))

    def test_report_readiness_lists_missing_coverage_verifier(self):
        for group in ('validation','report-extra'):
            n.stage_group(self.root,group,self.transfer(group))
        (self.root/n.C).unlink()
        self.assertEqual(n.readiness(self.root,'report')['status'],'READY')
        report=self.data('complete.json',{'state':'COMPLETE'})
        result=n.run(self.root,'report',self.p/'complete',report=report)
        self.assertEqual(result['status'],'BLOCKED')
        self.assertEqual(result['readiness']['status'],'BLOCKED')
        self.assertIn('RESOURCE_MISSING: '+n.C,result['readiness']['issues'])
        self.assertNotIn('execution',result)

if __name__=='__main__':unittest.main(verbosity=2)
