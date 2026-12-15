#!/usr/bin/env python3
"""Local inventory and structural checks. Does not certify a release."""
import ast, hashlib, json, pathlib, re, sys

ROOT=pathlib.Path(__file__).resolve().parent
PATTERNS={
    'private_key_header': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
    'github_token': re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b'),
    'aws_access_key': re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),
    'hf_token': re.compile(r'\bhf_[A-Za-z0-9]{25,}\b'),
}


def scan(root=ROOT):
    upstream=json.loads((root/'UPSTREAM_INVENTORY.json').read_text())
    expected={x['path']:x['sha256'] for x in upstream['files']}
    failures=[]; warnings=[]; inventory=[]
    for n in ('LICENSE','NOTICES.md'):
        p=root/n
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected.get(n): failures.append('Changed/missing attribution: '+n)
    for p in sorted(root.rglob('*')):
        if p.is_symlink(): failures.append('Symlink: '+str(p.relative_to(root))); continue
        if not p.is_file(): continue
        rel=p.relative_to(root); parts=rel.parts; name=rel.as_posix()
        if any(x in {'.git','.venv','.audit-venv','.audit','__pycache__','build','dist'} or x.endswith('.egg-info') for x in parts): continue
        data=p.read_bytes(); inventory.append({'path':name,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
        if name.startswith('.github/workflows/') or name.endswith(('.ipynb','.png','.jpg','.jpeg','.svg','.gif','.webp','.pt','.pth','.safetensors','.ckpt')): failures.append('Unexpected executable workflow or excluded asset: '+name)
        if p.suffix.lower() in {'.pem','.key','.p12','.pfx'} or p.name in {'.env','env'}: failures.append('Potential credential file: '+name)
        try: text=data.decode('utf-8')
        except UnicodeDecodeError: warnings.append('Binary requires manual review: '+name); continue
        if p.suffix=='.py':
            try: ast.parse(text,filename=name)
            except SyntaxError: failures.append('Python syntax error: '+name)
        # Avoid matching scanner's own literal regex definitions.
        if name=='audit_release.py': continue
        for kind,pattern in PATTERNS.items():
            for i,line in enumerate(text.splitlines(),1):
                if pattern.search(line): warnings.append(f'{kind}: {name}:{i} (value withheld)')
    return {'status':'BLOCKED_PENDING_FULL_AUDIT','structural_checks_passed':not failures,'failures':failures,'heuristic_secret_matches':warnings,'file_inventory':inventory,'limitations':['No online CVE resolution','No full history/secret scan','No legal clearance','No GPU/remote execution tests','No container or OS audit']}

if __name__=='__main__':
    result=scan(); out=ROOT/'.audit'; out.mkdir(exist_ok=True)
    (out/'local-inventory.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='file_inventory'},indent=2))
    print('Release remains blocked. Inventory written to .audit/local-inventory.json')
    sys.exit(2 if not result['failures'] else 1)
