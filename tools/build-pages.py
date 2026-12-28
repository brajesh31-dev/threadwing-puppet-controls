"""Build the original gallery preview and exact catalogued demos without layout or artwork changes."""
import html,json,re,shutil
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,tostring
root=Path(__file__).resolve().parents[1];out=root/'_site';base='https://brajesh31-dev.github.io/threadwing-puppet-controls/'
assert not out.exists()
out.mkdir()
for name in ('gallery.css','gallery-search.js','catalog.json','catalog-expansion-b.json','catalog-expansion-c.json','catalog-expansion-d.json','catalog-expansion-e.json','catalog-expansion-f.json','catalog-expansion-g.json','catalog-expansion-h.json','catalog-expansion-i.json','catalog-expansion-j.json','catalog-expansion-k.json','catalog-expansion-l.json','catalog-expansion-m.json','catalog-expansion-n.json','catalog-expansion-o.json','catalog-expansion-p.json','README.md','NOTICE.md'):
    shutil.copyfile(root/name,out/name)
for name in ('docs','controls'):
    shutil.copytree(root/name,out/name)
shutil.copytree(root/'art/layers',out/'art/layers')
shutil.copytree(root/'art/layers-c',out/'art/layers-c')
shutil.copytree(root/'art/layers-d',out/'art/layers-d')
shutil.copytree(root/'art/layers-e',out/'art/layers-e')
shutil.copytree(root/'art/layers-f',out/'art/layers-f')
shutil.copytree(root/'art/layers-g',out/'art/layers-g')
shutil.copytree(root/'art/layers-h',out/'art/layers-h')
shutil.copytree(root/'art/layers-i',out/'art/layers-i')
shutil.copytree(root/'art/layers-j',out/'art/layers-j')
shutil.copytree(root/'art/layers-k',out/'art/layers-k')
shutil.copytree(root/'art/layers-l',out/'art/layers-l')
shutil.copytree(root/'art/layers-m',out/'art/layers-m')
shutil.copytree(root/'art/layers-n',out/'art/layers-n')
shutil.copytree(root/'art/layers-o',out/'art/layers-o')
shutil.copytree(root/'art/layers-p',out/'art/layers-p')
for name in ('provenance.json','provenance-b.json','provenance-c.json','provenance-d.json','provenance-e.json','provenance-f.json','provenance-g.json','provenance-h.json','provenance-i.json','provenance-j.json','provenance-k.json','provenance-l.json','provenance-m.json','provenance-n.json','provenance-o.json','provenance-p.json'):
    shutil.copyfile(root/'art'/name,out/'art'/name)
catalog=json.loads((root/'catalog.json').read_text());assert len(catalog['components'])==catalog['implemented']
def meta(src,title,desc,url):
    e=lambda v:html.escape(v,quote=True)
    # Compact native source has implied head. Place links after the existing title, no original body changes.
    ins=f'<link rel="canonical" href="{e(url)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}"><meta name="twitter:card" content="summary">'
    result,n=re.subn(r'</title>',lambda m:m.group(0)+ins,src,count=1,flags=re.I)
    assert n==1
    return result
home=(root/'index.html').read_text();(out/'index.html').write_text(meta(home,'Threadwing Puppet Controls','Original marionette controls with layered physical motion and actual local state.',base))
urls=[base]
for item in catalog['components']:
    slug=item['slug'];assert re.fullmatch(r'[a-z][a-z0-9-]+',slug)
    path='controls/'+slug+'/demo.html';url=base+path
    src=(root/path).read_text();(out/path).write_text(meta(src,item['title']+' · Threadwing',item['description'],url));urls.append(url)
assert len(urls)==len(set(urls))
sitemap=Element('urlset',{'xmlns':'http://www.sitemaps.org/schemas/sitemap/0.9'})
for url in urls:SubElement(SubElement(sitemap,'url'),'loc').text=url
(out/'sitemap.xml').write_bytes(tostring(sitemap,encoding='utf-8',xml_declaration=True))
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
(out/'.nojekyll').touch()
print(f'Built {len(urls)} canonical preview routes; controls and artwork are unchanged.')
