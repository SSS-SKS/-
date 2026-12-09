from pathlib import Path
from html.parser import HTMLParser
import json,re,hashlib,base64
from check_core import verify
P=Path(__file__).parent
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.external=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if t=='script' and a.get('src'):self.external.append(a['src'])
  if t=='link' and a.get('rel')=='stylesheet':self.external.append(a.get('href'))
def check_archive(data):
    research = P / "research"
    evidence = json.loads((research / "evidence.json").read_text("utf-8"))
    citations = json.loads((research / "citation_map.json").read_text("utf-8"))
    catalog = json.loads((research / "figure_catalog.json").read_text("utf-8"))
    source_ids = {source["id"] for source in evidence["sources"]}
    assert data["sources"] == evidence["sources"], "Embedded source records differ from evidence.json"
    assert data["citations"] == citations == evidence["citations"], "Citation mapping differs"
    assert set(citations) <= source_ids, "Citation mapping references an unknown source"
    assert set(catalog) == {figure["number"] for figure in data["figures"]}, "Figure numbers differ"

    for figure in data["figures"]:
        number = figure["number"]
        metadata = {key: value for key, value in figure.items() if key not in {"number", "asset"}}
        assert metadata == catalog[number], f"Figure {number}: archived metadata differs"
        assert set(figure["ids"]) <= source_ids, f"Figure {number}: unknown source"
        paths = [research / folder / figure["file"] for folder in ("figures", "source")]
        matches = [path for path in paths if path.is_file()]
        assert len(matches) == 1, f"Figure {number}: expected exactly one archived image"
        assert hashlib.sha256(matches[0].read_bytes()).hexdigest() == figure["asset"], f"Figure {number}: image differs"

    model_dir = research / "model"
    files = {f"model/{path.name}": path for path in model_dir.iterdir() if path.is_file()}
    files["evidence.json"] = research / "evidence.json"
    for name in ("evidence-database.xlsx", "source-supplement.csv", "reference-map-v2.csv"):
        files[name] = P / "data" / name
    assert files.keys() == data["files"].keys(), "Download inventory differs from the archive"
    for name, path in files.items():
        embedded = base64.b64decode(data["files"][name], validate=True)
        archived = path.read_bytes()
        if path.suffix == ".json":
            assert json.loads(embedded) == json.loads(archived), f"Download differs: {name}"
        else:
            assert embedded == archived, f"Download differs: {name}"

    for appendix in data["appendices"]:
        assert not re.search(r"[\u0080-\u009f\ufffd]", appendix["html"]), f"Invalid text in appendix {appendix['id']}"


def main():
 h=(P/'index.html').read_text('utf-8');p=Page();p.feed(h)
 assert len(p.ids)==len(set(p.ids)) and not p.external
 d=json.loads(re.search(r'<script id="research-data" type="application/json">(.*?)</script>',h,re.S)[1])
 assert len(d['sources'])==84 and len({s['id'] for s in d['sources']})==84
 assert len(d['chapters'])==6 and len(d['appendices'])==8
 assert set(d['citations'].values())==set(range(1,77))
 assert len(d['figures'])==18 and len(d['assets'])==18
 assert {f['number'] for f in d['figures']}=={str(i) for i in range(1,9)}|{'A'+str(i) for i in range(1,11)}
 assert not list(P.rglob('*.docx')) and not list(P.rglob('*.crdownload'))
 for f in d['figures']:
  raw=base64.b64decode(d['assets'][f['asset']].split(',',1)[1]);assert hashlib.sha256(raw).hexdigest()==f['asset']
 for c in d['chapters']:
  for section in c['sections']:assert {int(n) for n in re.findall(r'\[(\d+)\]',section['text'])}<=set(range(1,77))
 check_archive(d)
 verify()
 print('PASS: portable four-view site; 6 chapters, 4 models, 84 sources, 76 references, 18 figures.')
if __name__=='__main__':main()
