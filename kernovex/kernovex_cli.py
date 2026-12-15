# SPDX-License-Identifier: Apache-2.0
"""Kernovex restricted preview CLI; no remote execution or credentials."""
import argparse, importlib.util, json, platform, shutil
from pathlib import Path
import re


def diagnostics():
    return {'version':'0.3.0','mode':'security-preview','python':platform.python_version(),
            'platform':platform.platform(),'commands':{x:bool(shutil.which(x)) for x in ('git','ssh','docker','nvidia-smi')},
            'modules':{x:importlib.util.find_spec(x) is not None for x in ('torch','transformers','optimum')},
            'remote_execution_enabled':False,'gpu_training_verified':False}


def main(argv=None):
    p=argparse.ArgumentParser(prog='kernovex',description='GPU training framework: restricted security preview')
    p.add_argument('--version',action='version',version='Kernovex Compute 0.3.0')
    s=p.add_subparsers(dest='command',required=True); s.add_parser('doctor'); init=s.add_parser('init'); init.add_argument('name')
    a=p.parse_args(argv)
    if a.command=='doctor': print(json.dumps(diagnostics(),indent=2)); return 0
    if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,63}',a.name): p.error('Use a simple project name, not a path.')
    d=Path(a.name); d.mkdir(mode=0o700,exist_ok=False)
    (d/'README.md').write_text('# '+a.name+'\n\nLocal project scaffold. GPU execution and deployment are not enabled.\n')
    (d/'.gitignore').write_text('.env\n*.key\n*.pem\n.venv/\n')
    print('Created local scaffold:',d); return 0

if __name__=='__main__': raise SystemExit(main())
