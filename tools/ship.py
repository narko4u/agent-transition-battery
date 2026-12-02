"""Ship a run result out of the machine that produced it.

Kaggle's output endpoint throttles on request rate, which once left a finished
run unreadable for hours. This helper gives every long run a second exit:

  1. prints one compact RESULT line to stdout, so the log alone carries the numbers
  2. uploads the JSON to a private Hugging Face dataset, so delivery does not
     depend on the platform that ran the job
  3. never raises. A failed upload must not kill a run that already computed.

Usage:
    python3 tools/ship.py --result work/w110.json --name w110-control
    python3 tools/ship.py --result work/w110.json --name w110-control --repo narko4u/wright-runs

On a remote runner set HF_TOKEN in the environment. Locally the token is read
from ~/.hermes/.env when the environment does not carry one. The value is never
printed.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import time

ENV_FILE = pathlib.Path.home() / '.hermes' / '.env'
DEFAULT_REPO = 'narko4u/wright-runs'


def token():
    for k in ('HF_TOKEN', 'HUGGINGFACE_TOKEN', 'HF_HUB_TOKEN'):
        if os.environ.get(k):
            return os.environ[k]
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            for k in ('HF_TOKEN', 'HUGGINGFACE_TOKEN', 'HF_HUB_TOKEN'):
                if line.startswith(k + '='):
                    return line.split('=', 1)[1].strip().strip('"').strip("'")
    return ''


def summarise(path):
    d = json.loads(pathlib.Path(path).read_text())
    return {k: v for k, v in d.items() if k not in ('results', 'rows', 'items')}


def ship(result, name, repo=DEFAULT_REPO, dry_run=False):
    path = pathlib.Path(result)
    if not path.exists():
        print('SHIP failed: no result file at %s' % path)
        return False
    try:
        summary = summarise(path)
    except Exception as e:
        summary = {'unparsed': str(e)[:120]}
    print('RESULT ' + json.dumps(summary, sort_keys=True, separators=(',', ':')), flush=True)

    if dry_run:
        print('SHIP dry run: would upload %s to %s' % (path, repo))
        return True
    tok = token()
    if not tok:
        print('SHIP skipped: no HF token available')
        return False
    hf = shutil.which('hf') or shutil.which('huggingface-cli')
    if not hf:
        print('SHIP skipped: hf CLI not on PATH')
        return False
    stamp = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())
    remote = 'runs/%s-%s.json' % (name, stamp)
    env = dict(os.environ, HF_TOKEN=tok)
    cmd = [hf, 'upload', repo, str(path), remote, '--repo-type', 'dataset']
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180, env=env)
    except subprocess.TimeoutExpired:
        print('SHIP failed: upload timed out')
        return False
    if r.returncode == 0:
        print('SHIP ok: https://huggingface.co/datasets/%s/blob/main/%s' % (repo, remote))
        return True
    print('SHIP failed: %s' % (r.stderr or r.stdout).strip().splitlines()[-1][:200])
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--result', required=True)
    ap.add_argument('--name', required=True)
    ap.add_argument('--repo', default=DEFAULT_REPO)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    ship(a.result, a.name, a.repo, a.dry_run)


if __name__ == '__main__':
    main()
