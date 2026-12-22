"""Link the intake applications to proofs and later readings. No network I/O.

The coverage checks verify an inventory and its links, not a theorem.
Use --build only when deliberately refreshing the derived Markdown.
"""

import argparse
import collections
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V = ROOT / 'verification'
CODES = {
    'P': 'published input with the application checked',
    'D': 'direct derivation or replacement at the indicated scope',
    'I': 'internal statement with its consuming arguments checked',
    'C': 'context or historical comparison only',
    'Q': 'qualification still needed'
}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def unique(pairs):
    result = {}
    for key, item in pairs:
        require(key not in result, 'duplicate key ' + key)
        result[key] = item
    return result


def load(path):
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def verify_notes(notes):
    paths = [item['path'] for item in notes]
    require(paths == sorted(p.relative_to(V).as_posix()
                            for p in V.glob('?/*.md')), 'missing or repeated note')
    # Invert the small, explicitly recorded amendments before testing the
    # historical hashes. Those hashes still refer to the first retained text.
    changes = load(V / 'corrections.json')
    require(set(changes) <= set(paths), 'unrecognized amendment')
    report = (V / 'ASSEMBLY.md').read_text(encoding='utf-8')
    for item in notes:
        p = V / item['path']
        data = p.read_bytes()
        if item['path'] in changes:
            delta = changes[item['path']]
            require(sha256(data).hexdigest() == delta['sha256'], 'amendment hash ' + p.name)
            require('## ' + delta['finding'] + '\n' in report, 'missing disposition')
            before = delta['before'].encode()
            after = delta['after'].encode()
            require(data.count(after) == 1 and before != after, 'ambiguous amendment')
            data = data.replace(after, before)
        require(sha256(data).hexdigest() == item['sha256'], 'note hash ' + p.name)
        lines = data.decode('utf-8').splitlines()
        blanks = item['trailing_blanks']
        tail = item['final_whitespace']
        require(all(k.isdecimal() and 1 <= int(k) <= len(lines)
                    and v.isspace() and '\n' not in v for k, v in blanks.items())
                and (not tail or tail.isspace()), 'whitespace ' + p.name)
        draft = '\n'.join(line + blanks.get(str(i), '')
                          for i, line in enumerate(lines, 1)) + tail
        require(sha256(draft.encode('utf-8')).hexdigest() == item['draft_sha256'],
                'submitted hash ' + p.name)


def index(apps, groups):
    rows = {}
    for key, group in groups.items():
        require(group['code'] in CODES and group['text'].strip(), 'incomplete ' + key)
        require(group['evidence'] and group['ids'], 'empty group ' + key)
        for source in group['evidence']:
            path = (V / source).resolve()
            require(path.is_file() and ROOT in path.parents, 'missing evidence ' + source)
        for name in group['ids']:
            require(name in apps and name not in rows, 'misassigned ' + name)
            rows[name] = key
    require(set(apps) == set(rows), 'coverage ' + str(sorted(set(apps) - set(rows))))
    require(len(rows) == 323 and sum(a['verdict'] == 'W' for a in apps.values()) == 28,
            'intake counts')
    return rows


def render(apps, groups):
    rows = index(apps, groups)
    topics = list(dict.fromkeys(record['bundle'] for record in apps.values()))
    counts = collections.Counter(groups[key]['code'] for key in rows.values())
    intro = [
        '# Current application record', '',
        '[Review guide](README.md) · [Original sites](../register/SITES.md) · '
        '[Findings](../FINDINGS.md) · [Group data](groups.json)', '',
        'Use the ID link for the precise consumer, source edition and earlier '
        'available–needed comparison. The decision beside it and the proof links '
        'in the group update that comparison. Where they differ, this later '
        'argument governs. A D entry may still use the published inputs identified '
        'in its proof. Counts refer to uses, not distinct works or theorems.', '',
        '| Now | Uses | Meaning |', '| --- | ---: | --- |'
    ]
    intro += ['| ' + k + ' | ' + str(counts[k]) + ' | ' + label + ' |'
              for k, label in CODES.items()]
    intro += ['', '## The 28 source qualifications at intake', '',
              'The W column of the [intake list](../register/OPEN.md) is historical. '
              'A new argument can settle the mathematical use while leaving the '
              'original attribution or a different edition uncollated. The group '
              'links below distinguish these cases.', '',
              '| Earlier W application | Now | Review |', '| --- | --- | --- |']
    for name, a in sorted(apps.items()):
        if a['verdict'] == 'W':
            k = rows[name]
            intro.append(f"| [{name}](#{name.lower()}) | {groups[k]['code']} "
                         f"| [{k}](#{k.lower()}) |")
    out = intro + ['', '## Justifications and consumers', '']
    for k, g in groups.items():
        links = []
        for url in g['evidence']:
            title = (V / url).read_text(encoding='utf-8').splitlines()[0].lstrip('# ')
            links.append('[' + title.replace('|', '·') + '](' + url + ')')
        out += [f'### {k}', '', '**' + g['title'] + '.** ' + g['text'], '',
                ' · '.join(links), '',
                '| ID and original application | Then | Now | Inference |',
                '| --- | --- | --- | --- |']
        for name in g['ids']:
            a = apps[name]
            number = topics.index(a['bundle']) + 1
            url = f"../register/topics/{number:02d}.md#{name.lower()}"
            cell = f'<a name="{name.lower()}"></a>[{name}]({url})'
            title = a['title'].replace('|', '&#124;')
            out.append(f"| {cell} | {a['verdict']} | {g['code']} | {title} |")
        out.append('')
    print('Matched', len(rows), 'application IDs in', len(groups), 'review groups.')
    print('Earlier W dispositions', dict(sorted(collections.Counter(
        groups[k]['code'] for name, k in rows.items() if apps[name]['verdict'] == 'W'
    ).items())))
    print('All dispositions', dict(sorted(counts.items())))
    return '\n'.join(out)


def main(build):
    notes = load(V / 'notes.json')
    verify_notes(notes)
    print('Verified revisions against', len(load(V / 'corrections.json')), 'earlier digests.')
    print('Verified', len(notes), 'submitted and retained note hashes.')
    catalog = load(ROOT / 'register' / 'catalog.json')
    groups = load(V / 'groups.json')
    apps = catalog['applications']
    text = render(apps, groups)
    bad = [{k: dict(g, ids=[]) if i == 0 else g for i, (k, g) in enumerate(groups.items())},
           dict(groups, DUPLICATE=next(iter(groups.values())))]
    for variant in bad:
        try:
            index(apps, variant)
        except ValueError:
            continue
        raise ValueError('negative inventory control')
    target = V / 'APPLICATIONS.md'
    if build:
        target.write_text(text, encoding='utf-8')
    require(target.read_text(encoding='utf-8') == text, 'outdated current ledger')
    print('Empty and duplicated review groups rejected. Derived ledger matched.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true')
    main(parser.parse_args().build)
