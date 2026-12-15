import contextlib, io, json, os, pathlib, tempfile, unittest
from kernovex.kernovex_cli import main, diagnostics

class PreviewTests(unittest.TestCase):
    def test_diagnostics(self):
        d=diagnostics(); self.assertFalse(d['remote_execution_enabled']); self.assertFalse(d['gpu_training_verified'])
    def test_doctor(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): self.assertEqual(main(['doctor']),0)
        self.assertEqual(json.loads(out.getvalue())['mode'],'security-preview')
    def test_invalid_command(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit): main(['setup-nodes'])
    def test_local_scaffold(self):
        old=os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp); self.assertEqual(main(['init','sample']),0)
                self.assertEqual(set(p.name for p in pathlib.Path('sample').iterdir()),{'README.md','.gitignore'})
                with self.assertRaises(FileExistsError): main(['init','sample'])
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit): main(['init','../escape'])
            finally: os.chdir(old)

class SourceTests(unittest.TestCase):
    def test_source_controls(self):
        root=pathlib.Path(__file__).resolve().parent
        self.assertFalse((root/'higgsfield').exists())
        self.assertFalse((root/'.github/workflows').exists())
        self.assertIn('weights_only=True',(root/'kernovex/llama/llama_utils.py').read_text())
        self.assertIn('trust_remote_code=False',(root/'kernovex/mistral/mistral_loader.py').read_text())
        self.assertFalse(list(root.rglob('*.ipynb')))
    def test_original_license(self):
        import hashlib
        root=pathlib.Path(__file__).resolve().parent
        original={x['path']:x['sha256'] for x in json.loads((root/'UPSTREAM_INVENTORY.json').read_text())['files']}
        for name in ('LICENSE','NOTICES.md'):
            self.assertEqual(hashlib.sha256((root/name).read_bytes()).hexdigest(),original[name])
    def test_all_python_parses(self):
        import ast
        root=pathlib.Path(__file__).resolve().parent
        for p in root.rglob('*.py'): ast.parse(p.read_text())

if __name__=='__main__': unittest.main()
