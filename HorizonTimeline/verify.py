"""Run with Python 3.11+ and PyMuPDF. Offline integrity and time-difference checks."""
import hashlib,json,zipfile,datetime as dt
from pathlib import Path
import fitz
base=Path(__file__).resolve().parent
for line in (base/'SHA256SUMS').read_text().splitlines():
    digest,path=line.split('  ',1)
    assert hashlib.sha256((base/path).read_bytes()).hexdigest()==digest,path
r=json.loads((base/'records.json').read_text())
parse=dt.datetime.fromisoformat
local=dt.timezone(dt.timedelta(hours=8))
ref=r["github"][0]
commit=parse(ref["committer_time"])
pr=parse(ref["opened_at"])
for x in r['saved_files']:
    path=base/'originals'/x['name']
    assert path.stat().st_size==x['size_bytes']
    saved=parse(x['created_at'])
    assert x['created_at']==x['modified_at'] and x['version_id']=='0' and saved<commit
    if path.suffix!='.pdf':continue
    doc=fitz.open(path)
    pdf_stamp=doc.metadata['creationDate']
    assert pdf_stamp.endswith("-00'00'")
    created=dt.datetime.strptime(pdf_stamp[:16],"D:%Y%m%d%H%M%S").replace(tzinfo=dt.timezone.utc)
    assert created < saved
    with zipfile.ZipFile(path.parent/(path.name.split('.')[0].removesuffix('-ZH')+'-Reproduction.zip')) as z:
        entry,=[n for n in z.namelist() if n.endswith('/'+path.name)]
        original=fitz.open(stream=z.read(entry),filetype='pdf')
        assert original.metadata["creationDate"]==pdf_stamp
        assert len(doc)==len(original) and all(a.get_text()==b.get_text() for a,b in zip(doc,original))
    print(path.name, 'UTC+8',created.astimezone(local).isoformat(), 'elapsed to commit',commit-created,'elapsed to PR',pr-created)
    if path.name=='RecoveryHorizons.pdf':
        assert 'opposite escape labels' in ' '.join(doc[2].get_text().split())
        assert 'Even perfect observation' in doc[11].get_text()
    if path.name=='RecoveryHorizons-ZH.pdf':
        assert '即便把过去测得毫无误差' in doc[0].get_text()
    if path.name=='HorizonTests.pdf':
        assert 'If two continuations' in doc[14].get_text()
    if path.name=='HorizonTests-ZH.pdf':
        assert '只读过去的算法' in doc[6].get_text()
for stamp,context in r['conversation_search_utc'][3:5]:
    print(context, 'elapsed to commit',commit-parse(stamp),'elapsed to PR',pr-parse(stamp))
for t in r['github']:
    assert t['author_time']==t['committer_time']
    assert parse(t['author_time'])<=parse(t['opened_at'])<=parse(t['merged_at'])
print('Checks passed. File integrity and time arithmetic only. No independent authentication of server or chat records.')
