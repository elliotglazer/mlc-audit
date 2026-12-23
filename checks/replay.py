"""Replay the pinned numerical checks and independently test rejection paths.

Run from any directory with one argument, the folder containing the five
original PDFs. No downloads. Requires CPython >= 3.8 and Poppler pdftotext.
"""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def match_bytes(program, args, output):
    run = subprocess.run([sys.executable, '-B', program, *map(str, args)],
                         cwd=ROOT, stdout=subprocess.PIPE, check=True)
    # Python ends printed lines with CRLF on Windows. The saved outputs use LF.
    transcript = run.stdout.replace(os.linesep.encode(), b'\n')
    require(transcript == (ROOT / 'checks' / output).read_bytes(),
            'Output mismatch in ' + program)
    print(output, sha256(transcript).hexdigest())


def reject(label, expected, operation):
    try:
        with redirect_stdout(StringIO()):
            operation()
    except (ArithmeticError, ValueError) as exc:
        require(expected in str(exc), 'Unexpected rejection of ' + label + ': ' + str(exc))
        print('Rejected ' + label)
    else:
        raise ValueError('Accepted ' + label)


def check_archive():
    history = ROOT / 'research' / 'earlier'
    rows = json.loads((history / 'sources.json').read_text(encoding='utf-8'))
    paths = {r['path'] for r in rows}
    files = {p.relative_to(history).as_posix() for p in history.rglob('*') if p.is_file()}
    require(len(paths) == len(rows) == 48 and files == paths | {'README.md', 'sources.json'},
            'Research inventory differs')
    for r in rows:
        key = r['path']
        digest = sha256((history / key).read_bytes()).hexdigest()
        require(digest == r['sha256'], 'Research hash ' + key)
        require(r['kind'] in {'original', 'extract', 'link edits'}, 'Research kind ' + key)
        require((digest == r['original_sha256']) == (r['kind'] == 'original'),
                'Unrecorded difference ' + key)
    print('Verified', len(rows), 'historical evidence files')


def controls(papers):
    a = runpy.run_path(str(ROOT / 'audit/check_jaswal.py'))
    b = runpy.run_path(str(ROOT / 'audit/check_primitive.py'))
    # Change one byte of just one *copy* of the first PDF in the manifest.
    alias, name, _ = a['PDFS'][0]
    path = papers / name
    if not path.exists():
        path = papers / (alias + '.pdf')
    altered = bytearray(path.read_bytes())
    altered[0] ^= 1
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / name).write_bytes(altered)
        reject('altered primary PDF', name, lambda: a['versions'](Path(tmp)))
    # Supply the period-p center for the putative period-kp witness.
    row = list(b['EXAMPLES'][0])
    row[6] = row[1]
    reject('lower-period witness', 'early return', lambda: b['certificate'](*row))
    # At c = -1 the critical orbit is exactly 0, -1, 0. For odd p the
    # tip polynomial is -1. The orbit stays bounded in this rejection test.
    row = list(b['EXAMPLES'][0])
    row[2] = ('-1', '0')
    reject('false tip coordinate', 'root', lambda: b['certificate'](*row))
    row = list(b['EXAMPLES'][1])
    row[3] = '1e-45'
    reject('parameter disk omitting the tip', 'parameters', lambda: b['certificate'](*row))
    reject('off-grid decimal', 'decimal input', lambda: b['decimal']('1e-81'))


def main(papers):
    check_archive()
    match_bytes('checks/register.py', ['--pdf-dir', papers], 'coverage.txt')
    match_bytes('audit/check_jaswal.py', [papers], 'arithmetic.txt')
    controls(papers)
    match_bytes('audit/check_primitive.py', [], 'primitive.txt')
    print('Matched all three saved outputs byte for byte.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 -B checks/replay.py DIRECTORY_WITH_PDFS')
    main(Path(sys.argv[1]).resolve())
