"""Validate and render the working audit register. Python 3.8+, standard library.

From the repository root use python checks/register.py for a read-only check or
python checks/register.py --build to refresh the derived Markdown and TSV files.
Pass --pdf-dir DIR to check the five source hashes and count citation labels
independently via pdftotext. This optional step does not fetch files.
"""
from pathlib import Path
import argparse
import collections
import hashlib
import html
import json
import re
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'register'
counts = {'F': (24,182,192), 'P': (69,272,274), 'S': (24,5,5),
          'N': (32,74,78), 'T': (165,166,173)}
short = dict(V='Statement checked', W='Source check open', D='Direct argument',
             I='Internal', C='Context')
guide = {'V':'Checked for the stated use in the indicated text. See its edition note for limits on final comparison.',
         'W':'A relevant working statement was checked. A final text or another qualification remains open.',
         'D':'An argument here or in a linked note supplies the needed step. Check its own inputs as well.',
         'I':'A result proved inside the series, or the internal argument replacing an attribution.',
         'C':'Comparison, motivation or method credit. This status carries no imported proof obligation.'}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(name):
    def unique(pairs):
        d = dict(pairs)
        require(len(d) == len(pairs), 'Duplicate JSON key in ' + name)
        return d
    return json.loads((BASE/name).read_text('utf-8'), object_pairs_hook=unique)

def validate(d, editions):
    apps, sources, sites = d['applications'], d['sources'], d['occurrences']
    f = {x['id']: x for x in d['files']}
    require(len(f)==len(d['files']), 'Duplicate file alias')
    require(set(sources)==set(editions), 'Unmatched edition')
    require(len(sources)==99 and sum(bool(s['labels']) for s in sources.values())==92,'Source count')
    require(set(apps) and len(sites)==722 and len(set(s['id'] for s in sites))==len(sites), 'Citation count or ID')
    for x in f.values():
        require(re.fullmatch('[0-9a-f]{64}',x['sha256']) and x['bytes']>0 and x['pages']>0
                and x['url'].startswith('https://'), 'Invalid file record '+x['id'])
    for k,e in editions.items():
        require(e['note'] and set(e['files'])<=set(f), 'Edition '+k)
    index = {s['id']:s for s in sites}
    roles = {'proof','aux','result','context','method','internal','standard','audit'}
    for k,a in apps.items():
        require(a['id']==k and re.fullmatch('[A-Z0-9-]+',k), 'Application ID '+k)
        require(a['verdict'] in short and a['role'] in roles, 'Status '+k)
        require(a['refs'] or a['manual'],'Missing consumer '+k)
        require(all(a[q].strip() for q in ('given','need','fit','title','bundle')),'Incomplete '+k)
        require(set(a['sources'])<=set(sources),'Unknown work '+k)
        require(len(a['refs'])==len(set(a['refs'])),'Repeated occurrence '+k)
        for i in a['refs']:
            require(i in index and index[i]['src'] in a['sources'], 'Inconsistent citation '+k+' '+i)
    require({i for a in apps.values() for i in a['refs']}==set(index),'Missing application')
    require({k for a in apps.values() for k in a['sources']}==set(sources),'Unused work')
    labels=set()
    for r in sites:
        require(r['src'] in sources and sources[r['src']]['labels'].get(r['f'])==r['label'], 'Alias '+r['id'])
        labels.add((r['f'],r['label']))
        require(r['f'] in counts and 1<=r['p']<=counts[r['f']][0], 'Page '+r['id'])
        require(all('\n' not in v and '\t' not in v for v in (r['label'],r['ref'])), 'Invalid TSV data')
    require(labels=={(p,v) for s in sources.values() for p,v in s['labels'].items()}, 'Unmatched bibliography')
    for p,(pages,groups,total) in counts.items():
        require(f[d['manuscripts'][p]]['pages']==pages, 'Page count '+p)
        entries=[s for s in sites if s['f']==p]
        groups_here=collections.defaultdict(list)
        for s in entries:
            groups_here[s['site']].append(s)
        require(len(entries)==total and len(groups_here)==groups,'Occurrence count '+p)
        require(list(groups_here)==[p+str(i+1).zfill(3) for i in range(groups)],'Citation sequence '+p)
        for site, members in groups_here.items():
            require(len({(m['p'],m['ref']) for m in members})==1,'Citation group '+site)
            for i,m in enumerate(members):
                require(m['id']==site+('' if len(members)==1 else chr(97+i)), 'Group suffix '+site)
    for k,s in d['notes'].items():
        require(re.fullmatch('H[1-9][0-9]*',k) and s.startswith('# '+k+' '),'Note '+k)
    return f,index

def check_sources(folder,d,files):
    for p,code in d['manuscripts'].items():
        x=files[code]
        choices=[folder/x['url'].split('/')[-2],folder/(code+'.pdf'),folder/(p+'.pdf')]
        path=next((y for y in choices if y.is_file()),None)
        require(path is not None and digest(path)==x['sha256'],'Source digest '+p)
        text=subprocess.check_output(['pdftotext','-layout','-enc','UTF-8',str(path),'-']).decode('utf-8')
        body=re.split(r'(?m)^[ \t]*References[ \t]*\r?$',text)
        require(len(body)==2,'Reference heading '+p)
        rows=[r for r in d['occurrences'] if r['f']==p]
        keys=sorted({r['label'] for r in rows},key=len,reverse=True)
        pattern=r'(?<![a-zA-Z])(?:'+'|'.join(re.escape(k) for k in keys)+r')(?![a-zA-Z0-9])'
        actual=[]
        for i,page in enumerate(body[0].split('\f'),1):
            normal=re.sub(r'\s+',' ',page).replace('HGG+99','HGG+ 99')
            actual.extend((i,k) for k in re.findall(pattern,normal))
        target=[(r['p'],r['label']) for r in rows]
        if target!=actual:
            extra=collections.Counter(actual)-collections.Counter(target)
            missing=collections.Counter(target)-collections.Counter(actual)
            raise ValueError(f'{p} page/label/order mismatch, extras {extra}, missing {missing}')
        print(f'{p}  SHA-256 matched, {len(actual)} page/label pairs in order')

def render(d,ed,files,occ):
    a,s=d['applications'],d['sources']
    texts={}
    def emit(path,items):
        body=items if isinstance(items,str) else '\n'.join(items)
        texts[path]=body.rstrip()+'\n'
    topics=list(dict.fromkeys(v['bundle'] for v in a.values()))
    def fname(topic):
        return 'topics/'+str(topics.index(topic)+1).zfill(2)+'.md'
    def app(k,base=''):
        return f"[{k}]({base}{fname(a[k]['bundle'])}#{k.lower()})"
    def source(k,base=''):
        return f'[{k}]({base}SOURCES.md#{k.lower()})'
    def fl(k):
        return f'[{k}](FILES.md#{k.lower()})'
    def page(r):
        link=files[d['manuscripts'][r['f']]]['url']+'#page='+str(r['p'])
        return f"[{r['f']} p. {r['p']}]({link})"
    def uses(key,item):
        return [k for k,ar in a.items() if item in ar[key]]
    def reftext(t):
        t=html.escape(t,quote=False)
        def link(m):
            v=m.group()
            if v in a:
                return app(v,'../')
            if v in d['notes']:
                return f'[{v}](../../notes/{v}.md)'
            if re.fullmatch('E[0-9]{2}',v):
                return f'[{v}](../../FINDINGS.md#{v.lower()})'
            return v
        return re.sub(r'\b(?:[A-Z0-9]+(?:-[A-Z0-9]+)+|[HE][0-9]+)\b',link,t)
    def cite(t):
        def repl(m):
            text=m.group().rstrip('.,')
            url=('https://doi.org/'+quote(text[4:],safe='/.-_')) if text.startswith('doi:') else ('https://arxiv.org/abs/'+text[6:])
            return '['+text+']('+url+')'+m.group()[len(text):]
        return re.sub(r'(?:doi:10\.[^ ;,]+|arXiv:(?:math/)?[\dv.]+)',repl,t)
    def clean(s):
        return html.escape(s,quote=False).replace('|','&#124;')
    totals=collections.Counter(x['verdict'] for x in a.values())
    r=['# Theorem and convention register','',
       f"**{d['date']} · intake snapshot**",
       '[Audit](../audit/jaswal-audit.md) · [Conventions](../CONVENTIONS.md) · [Findings](../FINDINGS.md) · [Source checks](OPEN.md) · [Research notes](../RESEARCH.md)','',
       '**[Current decisions and linked proofs](../verification/APPLICATIONS.md)** · The original statuses below belong to [d09a04a4](https://github.com/elliotglazer/mlc-audit/tree/d09a04a42482067bd596852522dd6057c765a248). The updates are separate, so that an earlier source warning is never mistaken for a review of a later proof.','',
       'Start with a [citation](SITES.md), a [work](SOURCES.md), or an [application ID](APPLICATIONS.md). The same shorthand can point to different papers. In particular, Jas26a in P means F, while Jas26a in F means P. Resolve it within its own paper before comparing claims.','',
       'The 699 bracketed citations expand to 722 references to 92 works. Seven additional sources support the audit. A single citation can support multiple steps. A single step can use multiple citations. The counts below refer to applications.','',
       '| Status | Count | Interpretation |','| --- | ---: | --- |']
    for k in short:
        r.append(f'| {k} · {short[k]} | {totals[k]} | {guide[k]} |')
    r+=['','Status describes the particular inference. It never certifies an entire paper. The [edition notes](SOURCES.md) flag additional comparisons, including when a substitute theorem or a direct argument suffices. A file hash establishes identity only. The figures do not count all uncited facts.','',
        '## Read by topic','','| Topic | Records | W at intake |','| --- | ---: | ---: |']
    for topic in topics:
        keys=[k for k,v in a.items() if v['bundle']==topic]
        r.append(f'| [{topic}]({fname(topic)}) | {len(keys)} | {sum(a[k]["verdict"]=="W" for k in keys)} |')
        t=['# '+topic,'','[Index](../README.md) · [Status key](../README.md) · [Sources](../SOURCES.md) · [Findings](../../FINDINGS.md)','']
        for k in keys:
            x=a[k]
            z=[f"[{i}](../SITES.md#{i.lower()}) · {occ[i]['f']} p. {occ[i]['p']}" for i in x['refs']]+x['manual']
            t+=['## '+k,'',f'[Current decision and proof](../../verification/APPLICATIONS.md#{k.lower()}) · Earlier record','',
                '**'+x['title']+'**  ',
                x['verdict']+' · '+short[x['verdict']]+(' · '+x['role'] if x['role'] not in ('context','internal') else '')+' · '+', '.join(source(m,'../') for m in x['sources']),'',
                '**Used at**  ',' · '.join(z),'',
                '**Available**  ',reftext(x['given']),'',
                '**Needed**  ',reftext(x['need']),'',
                '**Application**  ',reftext(x['fit']),'']
            if x['see']:
                t+=['**Related checks**  ',reftext(x['see']),'']
        emit('register/'+fname(topic),t)
    r+=['','## Data and reproduction','',
        '[PDF fingerprints](FILES.md) · [Occurrences TSV](occurrences.tsv) · [Register JSON](catalog.json) · [Edition metadata](editions.json) · [Checker and renderer](../checks/register.py)','',
        'The PDF viewer page counts from 1. A printed page number in a source statement need not equal its PDF page. Section references with no manuscript letter usually refer to the [audit](../audit/jaswal-audit.md). The linked pages of the preprints use the version-specific Zenodo file URLs.']
    emit('register/README.md',r)
    ti=['# Applications by ID at intake','', '[Current decisions and proofs](../verification/APPLICATIONS.md)','','[Register](README.md) · [Source inventory](SOURCES.md) · [Citation order](SITES.md)','',
        '| ID | Status | Use | Works |','| --- | --- | --- | --- |']
    op=['# Source qualifications at intake','','[Register](README.md) · [Edition notes](SOURCES.md) · [Findings](../FINDINGS.md)','',
        'These entries were marked W at [d09a04a4](https://github.com/elliotglazer/mlc-audit/tree/d09a04a42482067bd596852522dd6057c765a248). The [current record](../verification/APPLICATIONS.md) gives the subsequent disposition of each use. An alternate proof does not establish that two printings agree.','',
        '| Application | Work | Earlier obligation | Update |','| --- | --- | --- | --- |']
    for k in sorted(a):
        x=a[k]
        keys=', '.join(map(source,x['sources']))
        ti.append('| '+app(k)+' | '+x['verdict']+' | '+clean(x['title'])+' | '+keys+' |')
        if x['verdict']=='W':
            op.append('| '+app(k)+' | '+keys+' | '+clean(x['need'])+f' | [Evidence](../verification/APPLICATIONS.md#{k.lower()}) |')
    emit('register/APPLICATIONS.md',ti)
    emit('register/OPEN.md',op)
    src=['# Source inventory at intake','', '[Later application checks](../verification/APPLICATIONS.md) · [New sources and mathematical notes](../verification/README.md) · The text below preserves the earlier comparison, including access limitations.','','[Register](README.md) · [File hashes](FILES.md) · [Citations](SITES.md) · [Earlier qualifications](OPEN.md)','',
         'A bibliography entry identifies the cited work. The next paragraph identifies the text consulted or the limit of the comparison. Proof locations, conventions and the exact scope of each inference appear under the linked applications. File codes link to hashes and retrieval URLs. A source with no manuscript label was added during this audit.','']
    for k in sorted(s,key=str.casefold):
        x=s[k]
        y=ed[k]
        labels=' · '.join(f"{p} [{label}]" for p,label in x['labels'].items()) or 'Additional audit source'
        links=[fl(v) for v in y['files']]
        if y['url']:
            links+=['[Online text or record]('+y['url']+')']
        src+=['## '+k,'',cite(x['bib']),'',labels,'',y['note'],'']
        if links:
            src+=['**Evidence**  ',' · '.join(links),'']
        src+=['**Applications**  ', ' · '.join(app(j) for j in uses('sources',k)),'']
    emit('register/SOURCES.md',src)
    ff=['# Source file fingerprints','',
        '[Register](README.md) · [Edition notes](SOURCES.md) · [Citation order](SITES.md)','',
        'The identifiers below refer to PDF byte streams. M is F, and U is T. Other aliases can refer to working drafts, scans, book files or journal pages. URL content can change. Compare both the hash and the bibliographic entry before relying on a revision. The files themselves are not redistributed. Only files mapped to a work are used as application evidence.','']
    for k,y in sorted(files.items(),key=lambda t:t[0].casefold()):
        keys=[j for j in ed if k in ed[j]['files']]
        if not keys:
            continue
        ff+=['## '+k,'', ' · '.join(source(j) for j in keys)+' · [PDF]('+y['url']+') · '+str(y['pages'])+' pages · '+format(y['bytes'],',')+' bytes  ',
             'SHA-256 '+chr(96)+y['sha256']+chr(96),'']
    emit('register/FILES.md',ff)
    rows=['# Citation order','','[Register](README.md) · [Sources](SOURCES.md) · [TSV](occurrences.tsv)','',
          ' · '.join(f'[{k}](#{k.lower()})' for k in counts),'',
          'Suffixes a, b and c separate works in a single bracket. The page is the page of the cited label in the Jaswal PDF. The locator column retains the whole bracket with spaces normalized. The citations split across P pp. 14–15 and 17–18 were joined across the breaks.','']
    tsv=['id\tsite\tpaper\tpage\tkey\twork\tlocator\tapplications']
    for p in counts:
        rows+=['## '+p,'','| ID | PDF | Work | Locator | Application |','| --- | --- | --- | --- | --- |']
        for i,v in occ.items():
            if v['f']!=p:
                continue
            ids=uses('refs',i)
            rows.append(f'| <a name="{i.lower()}"></a>{i} | {page(v)} | {source(v["src"])} | {clean(v["ref"])} | '+', '.join(app(j) for j in ids)+' |')
            tsv.append('\t'.join([i,v['site'],p,str(v['p']),v['label'],v['src'],v['ref'],','.join(ids)]))
        rows+=['']
    emit('register/SITES.md',rows)
    emit('register/occurrences.tsv',tsv)
    for k,s0 in d['notes'].items():
        emit('notes/'+k+'.md',s0)
    return texts

def main():
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument('--build',action='store_true')
    opt.add_argument('--pdf-dir',type=Path)
    args=opt.parse_args()
    d,ed=load('catalog.json'),load('editions.json')
    files,occ=validate(d,ed)
    print(f"{len(d['applications'])} applications, {len(d['sources'])} works, {len(set(x['site'] for x in occ.values()))} brackets, {len(occ)} references")
    calculated=render(d,ed,files,occ)
    for path,body in calculated.items():
        target=ROOT/path
        if args.build:
            target.parent.mkdir(exist_ok=True,parents=True)
            target.write_bytes(body.encode('utf-8'))
        else:
            require(target.read_text('utf-8')==body,'Out of date '+path)
    print(f"{len(calculated)} derived files "+('generated' if args.build else 'matched'))
    for l in (ROOT/'checks/audit.sha256').read_text('utf-8').splitlines():
        h,p=l.split('  ',1)
        require(digest(ROOT/p)==h,'Changed audit file '+p)
    print('Original audit files matched')
    if args.pdf_dir:
        check_sources(args.pdf_dir,d,files)
    print('These are file, index and consistency checks only.')

if __name__ == '__main__':
    main()
