"""Reproduce the standalone TeX sources from the mathematical notes with Pandoc 3.9.

No network access. By default compare the result byte-for-byte with the release.
Use --write for a deliberate rebuild. Compile the .tex files separately.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / 'manuscript'
REV = 'audit-v1.0.0'
BASE = 'https://github.com/elliotglazer/mlc-audit/blob/' + REV + '/'
EDITION = 'PRIVATE EDITION 1.0.0 / 22 DECEMBER 2026'
FMT = 'markdown+tex_math_single_backslash-implicit_figures-raw_tex-smart-fancy_lists'
BOOKS = {
    'audit': (
        'I', 'The audit and its conclusions', 'The audit and its conclusions',
        r'The audit and\\its conclusions',
        'How the four cases fit together, where the proofs need clarification, and what the numerical certificates establish.',
        r'F denotes the assembly, P the primitive paper, S its supplement, N the multiplier paper and T the satellite paper. MAP connects claims to proofs. Numbers 1–15 follow the original review. The final two notes justify the separate examples and the scope of the comparisons.',
        'READING TEXT'),
    'geometry': (
        'II', 'Tuning, fibers and primitive geometry', 'Tuning, fibers and primitive geometry',
        r'Tuning, fibers and\\primitive geometry',
        'Supporting proofs for the copy criterion, the primitive estimates and the dynamical conclusions.',
        'The link above each chapter title opens the full mathematical note. Short codes here are reading aids. The proof notes keep their original numbering and the notation used in each local argument. See Volume I for the order of implication and the scope of older attributions.',
        'FULL PROOF NOTE'),
    'parameters': (
        'III', 'Satellite estimates and parameter space', 'Satellite estimates and parameter space',
        r'Satellite estimates\\and parameter space',
        'Multiplier charts, unbounded satellite records, the bounded case, boundary area and further consequences.',
        'The link above each chapter title opens the full mathematical note. Read the two record arguments after the chart estimates. The bounded case works at the original parameter. The measure argument uses a separate finite-level input. The notation and equation numbers in each note are local.',
        'FULL PROOF NOTE'),
}
# Short running titles are also used in the contents. Full titles head the chapters.
CONTENTS = {
    'audit': [
        ('REPORT', 'manuscript/assessment', 'Assessment and proof order'),
        ('GUIDE', 'manuscript/reading', 'The five manuscripts'),
        ('J3', 'i/certificates', 'Identifying two whole primitive copies'),
        ('J4', 'i/comparisons', 'Comparison statements and conventions')],
    'geometry': [
        ('J5', 'i/background', 'Common analytic and topological facts'),
        ('J2', 'i/dynamics', 'Local dynamics'),
        ('H4', 'notes/H4', 'Elementary reductions for landing and dynamics'),
        ('C1', 'c/applications', 'Classical statements and their precise uses'),
        ('E1', 'e/returns', 'Returns at arbitrary periods'),
        ('C2', 'c/strip', 'The value strip and finite tests'),
        ('B1', 'b/boundary', 'Individual straightening in a wake'),
        ('G5', 'g/tuning', 'Boundary projection and the cusp'),
        ('C3', 'c/moving', 'Continuous return disks'),
        ('C4', 'c/composition', 'Composition and uniqueness'),
        ('C5', 'c/cross', 'Detecting the prescribed copy'),
        ('H9', 'h/words', 'Marked phases and prefix order'),
        ('E2', 'e/copies', 'Copy periods and roots'),
        ('B2', 'b/KW-CLOSED', 'Closedness at rational angles'),
        ('A1', 'a/PERIODIC', 'Periodic separations'),
        ('B3', 'b/periodic', 'Endpoints in the separation argument'),
        ('A2', 'a/FIBERS', 'Components, fibers and exceptional parameters'),
        ('B4', 'b/Generator', 'The generator at a quadratic center'),
        ('B5', 'b/Membership', 'The full criterion for simple tunings'),
        ('A3', 'a/neighborhoods', 'Open connected neighborhoods'),
        ('F1', 'f/width', 'Marked surfaces and primitive amplification'),
        ('H2', 'notes/H2', 'Complex dilatation and normalization'),
        ('E3', 'e/charts', 'Compactness and the class equation'),
        ('F2', 'f/recovery', 'Recovering the parameter estimate'),
        ('F3', 'f/constants', 'Constants and numerical sensitivity'),
        ('D1', 'd/primitive', 'Second check of the primitive argument'),
        ('J1', 'i/phase-collars', 'Postcritical collars and the inverse limit'),
        ('F4', 'f/finite-boundary', 'Julia local connectivity'),
        ('F5', 'f/dispositions', 'The primitive applications in detail'),
        ('ZC', 'verification/final/c', 'Checking the single-copy charts'),
        ('ZD', 'verification/final/d', 'The parabolic comparison'),
        ('ZG', 'verification/final/g', 'Two uses of finite records')],
    'parameters': [
        ('H1', 'notes/H1', 'The twice-punctured plane'),
        ('H8', 'notes/H8', 'The multiplier and the target curve'),
        ('G1', 'g/G1', 'All periods away from multiplier one'),
        ('G2', 'g/G2', 'The critical values near one'),
        ('G3', 'g/G3', 'Limb bounds and chart applications'),
        ('N1', 'h/cross', 'Second check of the chart argument'),
        ('T0', 'h/h-sources', 'Coverings, motion and background results'),
        ('T1', 'h/h-first', 'The loop and the first record alternative'),
        ('T2', 'h/h-passage', 'Sibling access and passage errors'),
        ('T3', 'h/h-root', 'Entry, coordinates and inverse diameters'),
        ('T4', 'h/h-chain', 'The chain and the second record alternative'),
        ('T5', 'g/cross', 'Second check of the satellite estimates'),
        ('E4', 'e/sources', 'The published inputs and limb inequality'),
        ('E5', 'e/dl', 'The depth index for beau bounds'),
        ('E6', 'e/bounded', 'Finite levels, bounded type and all scales'),
        ('D2', 'd/cross', 'Independent parameter disk estimates'),
        ('D3', 'd/d-area', 'The finite-level exception and boundary area'),
        ('F6', 'f/finite-area', 'Transfers and the measure argument'),
        ('D4', 'd/d-model', 'The disk model and binary angles'),
        ('H6', 'notes/H6', 'The quantifiers for decorations'),
        ('H7', 'notes/H7', 'Effective consequences'),
        ('D5', 'd/d-consequences', 'Further consequences of the two theorems'),
        ('ZH', 'verification/final/h', 'From connecting curves to a covering annulus'),
        ('ZB', 'verification/final/b', 'The first level in the area argument'),
        ('ZE', 'verification/final/e', 'Uniformity along the full prefix'),
        ('ZF', 'verification/final/f', 'The first variation near multiplier one'),
        ('ZA', 'verification/final/a', 'Uniform decoration estimates')],
}
READING = [
    'Assembly and the direction of the fiber argument',
    'Disks in parameter space and area zero',
    'Primitive copies with arbitrary ancestry',
    'Explicit constants',
    'Uniform multiplier disks',
    'Satellite chains and the dynamical loop',
    'Uniform control at successive roots',
    'The sibling and the passage',
    'Wake rays and root coordinates',
    'Returns and continuous choice',
    'From the chain to a separating arc',
    'Dynamical results and simple tunings',
    'Marking and alignment',
    'Further source and estimate checks',
    'A lower bound for the primitive constant',
]
# Column fractions of the available text width, excluding gutters.
TABLES = {
    'manuscript/assessment': [[.192, .120, .228, .460]],    'manuscript/reading': [[.08, .44, .10, .38], [.34, .245, .415],
                           [.33, .18, .49], [.095, .175, .16, .315, .255],
                           [.325, .3375, .3375]],
    'd/d-model': [[.235, .44, .325]],
    'd/primitive': [[.30, .50, .20]],
    'h/h-chain': [[.11, .17, .115, .33, .275]],
    'i/comparisons': [[.49, .24, .27]],
    'f/constants': [[.31, .55, .14]],
}


def pandoc(text, source, target):
    command = ['pandoc', '-f', source, '-t', target, '--wrap=none',
               '--top-level-division=chapter']
    if source == 'json':
        command += ['--no-highlight']
    return subprocess.run(command, input=text, capture_output=True,
                          text=True, encoding='utf-8', check=True).stdout


def path_of(name):
    return ROOT / (('verification/' if name[1] == '/' else '') + name + '.md')


def rewrite_links(tree, path, counts):
    """Resolve citations from within the source note, keeping its relative anchors."""
    if isinstance(tree, list):
        for t in tree:
            rewrite_links(t, path, counts)
    if isinstance(tree, dict):
        if tree.get('t') == 'Link':
            link = tree['c'][2][0]
            history = ('https://github.com/elliotglazer/personal-research/blob/'
                       'b5736945da9a4663938edeaaa21cb8c55421ecfc/projects/mandelbrot/')
            if link.startswith(history):
                saved = 'research/earlier/' + link[len(history):]
                assert (ROOT / saved).is_file()
                tree['c'][2][0] = BASE + saved
            elif link.startswith('https://github.com/elliotglazer/mlc-audit/'):
                tree['c'][2][0] = link.replace('/d09a04a/',
                    '/d09a04a42482067bd596852522dd6057c765a248/')
            elif not link.startswith(('http://','https://')):
                name, sep, sub = link.partition('#')
                file = (path.parent / name).resolve() if name else path
                assert file.is_file() and ROOT in file.parents, (path.name, link)
                tree['c'][2][0] = BASE + file.relative_to(ROOT).as_posix() + sep + sub
        if tree.get('t') == 'Math':
            counts[tree['c'][0]['t']] += 1
        if tree.get('t') in ('RawBlock','RawInline'):
            raise ValueError((path, tree))
        for sub in tree.values():
            rewrite_links(sub, path, counts)


def for_print(s, name, href):
    """Omit duplicate bibliographic tables/code only, shortening displayed fingerprints."""
    if name == 'e/sources':
        s = s.split('## Application decisions at the fixed revision')[0].rstrip()
        s += '\n\n[See the ID-by-ID application table in the full note.](' + href + ')\n'
    if name == 'f/constants':
        start, end = s.index('## Reproduction and scope'), s.index('## Supplementary majorant')
        s = (s[:start] + '[The original test program, invocation and controls appear in the full note.]('
             + href + ')\n\n' + s[end:])
        s = re.sub(r'(?ms)^~~~.*?^~~~\s*', '', s)
        s = re.sub(r'(?ms)^\x60{3}.*?^\x60{3}\s*',
                   '[The code is retained in the full note.](' + href + ')\n\n', s)
    # Only the print edition shortens identifiers. Do not alter URLs.
    def receipt(m):
        text = m.group()
        if 'SHA-256' in text.splitlines()[0] or 'Digest' in text.splitlines()[0]:
            return ('[See the full note for the file table and exact digests.]('
                    + href + ')\n')
        return text
    s = re.sub(r'(?m)^\|[^\n]*\n\| ?[-:][^\n]*\n(?:\|[^\n]*(?:\n|$))+', receipt, s)
    s = re.sub(r'(?<![/\w])([0-9a-f]{12})(?:[0-9a-f]{28}|[0-9a-f]{52})(?!\w)',r'\1…',s)
    # Keep prose in the heading when it also contains an application ID.
    s = s.replace(r'The period really is $q$', 'The exact period')
    s = s.replace(r'Overlap and the factor $e$', 'Overlap and the covering degree')
    return s


def typeset_table(s, widths):
    values = list(widths)
    def replace(m):
        row = m.group()
        if not values:
            raise ValueError(row[:180])
        proportions = values.pop(0)
        assert abs(sum(proportions)-1) < .001
        fractions = iter(proportions)
        def next_width(m):
            return r'\real{%.4f}' % next(fractions)
        row, n = re.subn(r'\\real\{[\d.]+\}', next_width, row)
        if n == 0:
            l = len(proportions)
            cols = ''.join(r'>{\raggedright\arraybackslash}p{(\linewidth - %d\tabcolsep) * \real{%.4f}}' %
                           (2*l-2,x) for x in proportions)
            old = '@{}' + l*'l' + '@{}'
            assert old in row, row[:170]
            row = row.replace(old, '@{}' + cols + '@{}')
        else:
            assert n == len(proportions), (n, proportions)
        return ('{\\small\\sffamily\\setlength{\\tabcolsep}{4pt}\n'
                + row + '\n}')
    s = re.sub(r'(?s)\{\\def\\LTcaptype.*?\\end\{longtable\}\s*\}', replace, s)
    assert not values, ('Unrecognized table',values)
    return s


def display(m):
    inside = m.group(1).strip()
    # Set the two longest lists in the parameter recovery proof on two lines.
    if inside.startswith((r'\Theta_1=3^{\lceil16/', r'R_*=(100D_* /')):
        cut = r'\quad\epsilon=' if inside.startswith(r'\Theta_1') else r'\quad \Theta_3='
        left, right = inside.split(cut, maxsplit=1)
        inside = (r'\begin{gathered}' + left.rstrip() + r'\\' +
                  cut.replace(r'\quad','') + right + r'\end{gathered}')
    tag = re.search(r'\\tag\{([^{}]*)\}', inside)
    if tag:
        inside = inside.replace(tag.group(), '').rstrip() + r'\qquad (' + tag.group(1) + ')'
    return '\\[\n\\formula{' + inside + '}\n\\]'


def chapter(key, number, name, short):
    path = path_of(name)
    url = BASE + path.relative_to(ROOT).as_posix()
    original = path.read_text(encoding='utf-8')
    heading, s = original.split('\n', maxsplit=1)
    heading = heading.lstrip('# ').strip().replace(' • ', ' · ')
    assert not re.search(r'[\\{}%&_$#]',heading), heading
    s = for_print(s, name, url)
    if name == 'manuscript/reading':
        s = re.sub(r'(?m)^## (\d+)\. ', r'# \1. ',s)
    tree = json.loads(pandoc(s, FMT, 'json'))
    counts = {'InlineMath': 0, 'DisplayMath': 0}
    rewrite_links(tree, path, counts)
    tex = pandoc(json.dumps(tree), 'json', 'latex')
    if r'\$' in tex or r'\textbackslash' in tex or r'\begin{verbatim}' in tex:
        raise ValueError((name, [l[:155] for l in tex.splitlines()
                           if re.search(r'\\\$|\\textbackslash|\\begin\{verbatim\}',l)][:3]))
    # Every pair of delimiters must survive both Pandoc conversions.
    actual = [counts['InlineMath'], counts['DisplayMath']]
    expected = [(s.count('$') - 2*s.count('$$'))//2 + s.count(r'\('),
                s.count('$$')//2 + s.count(r'\[')]
    if actual != expected or any(a!=b for a,b in zip(actual,[tex.count(r'\('),tex.count(r'\[')])):
        raise ValueError(('Math mismatch',name,expected,actual))
    tex = typeset_table(tex, TABLES.get(name,[]))
    tex = re.sub(r'(?s)\\\[(.*?)\\\]',display,tex)
    tex = re.sub(r'\\label\{[^{}]*\}', '', tex)
    tex = tex.replace(r'_\mathbb Q',r'_{\mathbb Q}')
    tex = tex.replace(r'{2\over\sinh 1}', r'\frac{2}{\sinh 1}')
    tex = tex.replace(r'{1+\epsilon/100\over 1-\epsilon/100}', r'\frac{1+\epsilon/100}{1-\epsilon/100}')
    if name == 'manuscript/reading':
        def readhead(m):
            k = int(m.group(1))
            return filehead('%02d' % k, READING[k-1], m.group(2), url)
        tex, n = re.subn(r'(?m)^\\chapter\{(\d+)\. (.*?)\}$',readhead,tex)
        assert n == len(READING)
    if name == 'manuscript/assessment':
        needle = r'\section{Reading guide by claim}'
        assert tex.count(needle) == 1
        tex = tex.replace(needle, filehead('MAP', 'Reading guide by claim',
                          'Reading guide by claim', url+r'\#reading-guide-by-claim'))
    # A volume index is separate from application IDs and equation numbers.
    label = key if number is None else number
    heading = re.sub(r'^(?:G[1-4]\. |H[1-8] · |KW-CLOSED \| )','',heading)
    output = ['% ' + path.relative_to(ROOT).as_posix(),
              filehead(label,short,heading,url), tex.strip()]
    return '\n\n'.join(output),actual


def filehead(label,short,title,url):
    heading = r'\fileheading{' + '}{'.join((label, short, title, url)) + '}'
    # Avoid brief carry-over paragraphs before a new chapter.
    compact = {'06': .985, '10': .979, '11': .976, '15': .988, 'II.03': .969,
               'II.11': .971, 'II.18': .99, 'II.26': .994, 'III.18': .976,
               'III.21': .971}
    if label in compact:
        heading += ('\n' + r'\setlength{\parskip}{3.7pt plus .9pt minus .4pt}' +
                    r'\linespread{%.3f}\selectfont' % compact[label])
    return heading


def typeset(book, write):
    desc = BOOKS[book]
    fields = dict(zip(('roman','title','short','cover','blurb','guide','sectiontype'),desc))
    fields.update(edition=EDITION,rev=REV)
    beginning = (MS/'design.tex').read_text(encoding='utf-8')
    for k,v in fields.items():
        beginning = beginning.replace('@@'+k+'@@',v)
    assert '@@' not in beginning
    parts = [beginning.rstrip()]
    total = [0, 0]
    for index, (code, name, short) in enumerate(CONTENTS[book],1):
        number = None if book == 'audit' else desc[0] + '.%02d' % index
        text, counts = chapter(code, number, name, short)
        parts.append(text)
        total = [x+y for x,y in zip(total,counts)]
    parts.append(r'\end{document}')
    result = '\n\n'.join(parts)+'\n'
    result = '\n'.join(line.rstrip() for line in result.split('\n'))
    path = MS/(book+'.tex')
    if write:
        path.write_text(result, encoding='utf-8')
    if result.encode() != path.read_bytes():
        raise ValueError('Outdated or different TeX source: '+book)
    print('%s: %d inline, %d display formulas. TeX matched.'%(book,*total))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write', action='store_true')
    cli.add_argument('--book', choices=BOOKS)
    args = cli.parse_args()
    for book in ([args.book] if args.book else BOOKS):
        typeset(book,args.write)
