import json, pathlib, urllib.request, urllib.parse
root=pathlib.Path(__file__).parent
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'TableGamesGraphicsLab/1.0'})
    with urllib.request.urlopen(req,timeout=90) as r: return r.read()
catalog=json.loads(get('https://api.polyhaven.com/assets?t=models'))
report=[]
for a in json.loads((root/'assets.json').read_text()):
    try:
        id=a['id'] if a['id'] in catalog else next(k for k,v in catalog.items() if v.get('name','').lower()==a['query'].lower())
        files=json.loads(get('https://api.polyhaven.com/files/'+id))
        url=files['gltf']['1k']['gltf']['url']
        dest=root/'assets'/a['id'];dest.mkdir(parents=True,exist_ok=True)
        model=json.loads(get(url))
        for section in ('buffers','images'):
            for i,item in enumerate(model.get(section,[])):
                uri=item.get('uri','')
                if not uri or uri.startswith('data:'):continue
                name=section+str(i)+pathlib.PurePosixPath(urllib.parse.urlparse(uri).path).suffix
                (dest/name).write_bytes(get(urllib.parse.urljoin(url,uri)))
                item['uri']=name
        (dest/'model.gltf').write_text(json.dumps(model))
        report.append({'id':id,'source':'https://polyhaven.com/a/'+id,'license':'CC0','status':'downloaded'})
    except Exception as e:report.append({'id':a['id'],'status':'failed','error':str(e)})
(root/'asset-report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
if any(a['status']=='failed' for a in report):raise SystemExit(1)
