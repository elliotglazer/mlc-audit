"""Verify the versioned local audit package. No network requests.

Usage: python3 -B checks/release.py --pdf-dir /path/to/papers --rebuild
Use --manifest-only for file integrity alone. --rebuild needs a populated
Tectonic cache and Pandoc. The release manager uses --write-manifest only
after staging the intended files and before staging release.sha256.
"""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / 'manuscript'
CHECKS = ROOT / 'checks'
MANIFEST = 'checks/release.sha256'
REV = 'audit-v1.0.0'
REPO = '/elliotglazer/mlc-audit/'
VOLUMES = {'audit': (76, ['REPORT', 'MAP', 'GUIDE'] +
                    ['%02d' % i for i in range(1, 16)] + ['J3', 'J4']),
           'geometry': (189, ['II.%02d' % i for i in range(1, 33)]),
           'parameters': (157, ['III.%02d' % i for i in range(1, 28)])}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(*cmd):
    # Text output has CRLF line ends on Windows. The saved transcripts use LF.
    return subprocess.check_output(cmd, cwd=ROOT).replace(os.linesep.encode(), b'\n')


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def tracked():
    if not (ROOT / '.git').exists():
        return None
    raw = run('git', 'ls-files', '-z').decode('utf-8').split('\0')
    return set(raw) - {'', MANIFEST}


def write():
    files = tracked()
    require(files and 'RELEASE.md' in files, 'Stage release files first')
    rows = []
    for name in sorted(files):
        p = ROOT / name
        require(p.is_file() and not p.is_symlink(), name)
        rows.append(digest(p) + '  ' + name + '\n')
    (ROOT / MANIFEST).write_bytes(''.join(rows).encode())
    print('Wrote', len(rows), 'hashes. Stage the manifest, then verify.')


def parse(lines):
    rows = {}
    for line in lines:
        m = re.fullmatch(r'([0-9a-f]{64})  ([a-zA-Z0-9_./+-]+)', line)
        require(m, 'Malformed manifest line')
        h, name = m.groups()
        p = ROOT / name
        require(name not in rows and name != MANIFEST, 'Duplicate/self entry ' + name)
        require(ROOT in p.resolve().parents and p.resolve() == p and
                p.relative_to(ROOT).as_posix() == name, 'Invalid name ' + name)
        rows[name] = h
    require(rows and list(rows) == sorted(rows), 'Empty or unordered manifest')
    return rows


def manifest():
    lines = (ROOT / MANIFEST).read_text(encoding='utf-8').splitlines()
    rows = parse(lines)
    files = tracked()
    if files is not None:
        require(files == set(rows), 'Manifest differs from tracked paths: ' +
                repr(sorted(files ^ set(rows))))
    for name, expected in rows.items():
        p = ROOT / name
        require(p.is_file() and digest(p) == expected, 'Hash mismatch ' + name)
    for bad in (lines + [lines[-1]], [lines[0][1:]] + lines[1:]):
        try:
            parse(bad)
        except ValueError:
            continue
        raise ValueError('Manifest negative control')
    print('Verified', len(rows), 'file hashes. Duplicate and malformed records rejected.')


def replay(folder):
    py = [sys.executable, '-B']
    subprocess.run([*py, 'checks/test_register.py'], cwd=ROOT, check=True)
    subprocess.run([*py, 'checks/current.py'], cwd=ROOT, check=True)
    groups = json.loads((ROOT / 'verification/groups.json').read_text(encoding='utf-8'))
    results = Counter(g['code'] for g in groups.values() for _ in g['ids'])
    require(results == dict(D=154, P=60, I=42, C=67), 'Unexpected disposition totals')
    for task, args in [('majorants', [])] + ([('replay', [folder])] if folder else []):
        transcript = run(*py, 'checks/' + task + '.py', *args)
        require(transcript == (CHECKS / (task + '.txt')).read_bytes(), task + ' differs')
        print(task, 'matched its saved output', sha256(transcript).hexdigest())
    if not folder:
        print('Source PDFs not provided. Skipping their checks and the full replay.')
        subprocess.run([*py, 'checks/register.py'], cwd=ROOT, check=True)


@lru_cache(None)
def anchors(file):
    t = file.read_text(encoding='utf-8')
    headings = re.findall(r'(?m)^#{1,6}[ \t]+([^\n]+)$', t)
    return ({re.sub(r'[^\w -]', '', s.lower().strip()).replace(' ', '-') for s in headings}
            | set(re.findall(r'<a name="([^"]+)">', t)))


def check_url(url):
    u = urlsplit(url)
    require(u.scheme == 'https' and u.netloc and not any(x.isspace() for x in url), url)
    if u.hostname != 'github.com' or not u.path.startswith(REPO):
        return 'external'
    how, ref, *rest = u.path[len(REPO):].split('/')
    require(how in ('tree', 'blob'), url)
    require(ref == REV or re.fullmatch('[0-9a-f]{40}', ref), url)
    name = unquote('/'.join(rest))
    target = (ROOT / name).resolve()
    require((target == ROOT or ROOT in target.parents) and
            (target.is_dir() if how == 'tree' else target.is_file()), url)
    if u.fragment:
        require(unquote(u.fragment) in anchors(target), url)
    return 'release' if ref == REV else 'historical'


def content(path):
    text = run('pdftotext', '-layout', '-enc', 'UTF-8', path, '-')
    links = run('pdfinfo', '-url', path)
    return text, links


def inspect(book):
    path = MS / (book + '.pdf')
    n, labels = VOLUMES[book]
    txt, links = content(path)
    pages = txt.decode('utf-8').split('\f')
    if pages and not pages[-1].strip():
        pages.pop()
    require(len(pages) == n and all(len(page.strip()) > 120 and '\ufffd' not in page
                                    for page in pages), 'Page or character issue ' + book)
    index = []
    for number, page in enumerate(pages[2:], 1):
        match = re.search(r'(?m)^([A-Z0-9.]+)\s*/\s*(?:READING TEXT|FULL PROOF NOTE)\s*$', page)
        if match:
            code = match.group(1)
            index.append(code)
            line = r'(?m)^' + re.escape(code) + r'[ \t]+.*?[ \t]+' + str(number) + r'[ \t]*$'
            require(re.search(line, pages[1]), 'Contents entry ' + code)
    require(index == labels, 'Missing or reordered chapter in ' + book)
    counts = Counter()
    for line in links.decode('utf-8').splitlines()[1:]:
        pg, kind, url = line.split(maxsplit=2)
        require(1 <= int(pg) <= n and kind == 'Annotation', line)
        counts[check_url(url)] += 1
    require(counts['release'] >= len(labels) + 8, 'Missing release links ' + book)
    print(book, n, 'pages,', len(labels), 'contents entries, URL annotations', dict(counts))
    return counts


def image_digest(path):
    h = sha256()
    with subprocess.Popen(['pdftoppm', '-scale-to', '800', path],
                          cwd=ROOT, stdout=subprocess.PIPE) as proc:
        count = 0
        for chunk in iter(lambda: proc.stdout.read(1 << 20), b''):
            h.update(chunk)
            count += len(chunk)
        require(proc.wait() == 0 and count > 1000000, 'Rendering failed ' + path.name)
    return h.hexdigest()


def rebuild():
    receipt = run(sys.executable, '-B', 'checks/typeset.py').decode('utf-8')
    print(receipt, end='')
    with TemporaryDirectory() as tmp:
        for book in VOLUMES:
            src = MS / (book + '.tex')
            fresh = Path(tmp) / (book + '.pdf')
            p = subprocess.run(['tectonic', '--untrusted', '-C', '--keep-logs',
                                '--outdir', tmp, src], cwd=ROOT,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if p.returncode:
                sys.stderr.buffer.write(p.stdout)
                p.check_returncode()
            log = fresh.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
            for problem in ('Overfull', 'Missing character:', 'Undefined control sequence',
                            'There were undefined references', 'Invalid UTF-8 byte'):
                require(problem not in log, book + ' ' + problem)
            original = src.with_suffix('.pdf')
            require(content(original) == content(fresh), 'Text or link mismatch ' + book)
            pixels = image_digest(fresh)
            require(image_digest(original) == pixels, 'Page image mismatch ' + book)
            row = book + ' matched text, annotations and 800-pixel rendering ' + pixels
            print(row)
            receipt += row + '\n'
    require(receipt.encode('utf-8') == (CHECKS / 'print.txt').read_bytes(),
            'Rendering transcript differs')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--pdf-dir', type=Path)
    cli.add_argument('--manifest-only', action='store_true')
    cli.add_argument('--write-manifest', action='store_true')
    cli.add_argument('--rebuild', action='store_true')
    args = cli.parse_args()
    if args.write_manifest or args.manifest_only:
        if args.pdf_dir or args.rebuild or (args.write_manifest and args.manifest_only):
            cli.error('Run a manifest-only operation separately')
    if args.write_manifest:
        write()
        return
    manifest()
    if args.manifest_only:
        return
    replay(args.pdf_dir.resolve() if args.pdf_dir else None)
    counts = sum((inspect(book) for book in VOLUMES), Counter())
    require(counts['release'] > 800, 'URL annotation loss')
    print('Combined URL annotations', dict(counts))
    if args.rebuild:
        rebuild()
    print('Completed the requested file and consistency checks.')


if __name__ == '__main__':
    main()
