"""Offline checks for the navigation proposal; no external fetches."""
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
import json
import sys
from build import build

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.attrs, self.links, self.scripts = [], [], []
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        self.attrs.append((tag,data))
        if tag == "a":
            self.links.append(data["href"])
        if tag == "script":
            self.scripts.append(data)

def check(source):
    index = json.loads((source / "discovery.json").read_text())
    official = {x["web"] for x in index["sources"]}
    projects = {x["web"] for x in index["sources"] if x["id"] in ("nari","manna","collective","homo-deus","celestia","inspiration")}
    with TemporaryDirectory() as td:
        out = Path(td)/"preview"
        origin = "https://example.invalid"
        build(source,out,origin,True)
        assert {p.name for p in out.iterdir()} == {"index.html","ru.html","llms.txt","discovery.json","robots.txt","sitemap.xml"}
        for name in ("llms.txt","discovery.json"):
            assert (source/name).read_bytes() == (out/name).read_bytes()
        assert "Disallow: /" in (out/"robots.txt").read_text()
        for lang, filename, alternate in (("en","index.html","ru.html"),("ru","ru.html","index.html")):
            html=(out/filename).read_text()
            p=Page();p.feed(html)
            assert ("html", {"lang":lang}) in p.attrs
            assert projects.issubset(p.links)
            assert alternate in p.links and "llms.txt" in p.links and "discovery.json" in p.links
            assert "L0" in html and "v2.0.0" in html and "0.1.1-rc2" in html
            assert any(a.get("name")=="robots" and a["content"]=="noindex,nofollow" for _,a in p.attrs)
            assert p.scripts == [{"type":"application/ld+json"}]
            assert not any(t in ("form","iframe","input","img") for t,_ in p.attrs)
            assert any(a.get("rel")=="canonical" and a.get("href")==origin+"/"+filename for _,a in p.attrs)
            assert any(a.get("rel")=="alternate" and a.get("href")==origin+"/"+alternate for _,a in p.attrs)
            for href in p.links:
                if not href.startswith("https://"):
                    assert (out/href).is_file(),href
            print(f"{lang}: {len(p.links)} visible links, 6/6 passports, no executable JS, accessible local source links")
        root=ElementTree.parse(out/"sitemap.xml").getroot()
        assert {e.text for e in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")} == {origin+"/index.html",origin+"/ru.html"}
        out2=Path(td)/"candidate"
        build(source,out2,"https://example.invalid",False)
        assert "Sitemap: https://example.invalid/sitemap.xml" in (out2/"robots.txt").read_text()
        assert 'content="index,follow"' in (out2/"index.html").read_text()
        try:
            build(source,out,origin,True)
        except FileExistsError:
            pass
        else:
            raise AssertionError("must not overwrite existing output")
        for bad in ("http://example.invalid","https://example.invalid/path","https://user:secret@example.invalid","https://bad\"example.invalid"):
            try:
                build(source,Path(td)/"bad",bad,True)
            except ValueError:
                pass
            else:
                raise AssertionError(f"accepted invalid origin: {bad}")
        print("PASS: 6 expected files; byte-identical index/llms; valid sitemap; preview vs public-candidate robots; non-overwrite; rejects invalid origins.")

if __name__=="__main__":
    check(Path(sys.argv[1]))
