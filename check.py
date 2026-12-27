"""Re-run the offline numerical checks listed below with Python 3.
The source inventory covers the paper and checks. Output comparisons are
reported separately because floating-point printing can vary across platforms.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
PROGRAMS=["experiments/caps.py","experiments/transition.py","experiments/finite.py"]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record',action='store_true',help='save a new verification record')
    args=parser.parse_args()
    if not __debug__ or sys.flags.optimize:
        raise SystemExit('Please enable assertions.')
    paths=[p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts
           and p.suffix in ('.tex','.py','.pdf') and '__pycache__' not in p.parts]
    files=[{'file':p.relative_to(ROOT).as_posix(),'sha256':sha(p.read_bytes())}
           for p in sorted(paths)]
    log=ROOT/'verification.json'
    if not args.record:
        ref=json.loads(log.read_text(encoding='utf8'))
        if ref['files']!=files:
            raise SystemExit('Paper or check source differs from the recorded version.')
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',
             MKL_NUM_THREADS='1',PYTHONIOENCODING='utf-8')
    env.pop('PYTHONOPTIMIZE',None)
    record=dict(python=platform.python_version(),files=files,checks={})
    for name in PROGRAMS:
        run=subprocess.run([sys.executable,'-B',str(ROOT/name)],cwd=ROOT,env=env,
                           capture_output=True,encoding='utf8',errors='replace')
        if run.returncode:
            raise SystemExit(run.stdout+'\n'+run.stderr)
        lines=run.stdout.strip().splitlines()
        record['checks'][name]=lines
        print('PASS',name)
        if not args.record and lines!=ref['checks'][name]:
            raise SystemExit('Output differs. Inspect '+name+' and verification.json.')
    if args.record:
        log.write_bytes((json.dumps(record,indent=2,ensure_ascii=False)+'\n').encode('utf8'))
        print('Wrote verification.json')
    else:
        print('Recorded sources and outputs match.')


if __name__=='__main__':
    main()
