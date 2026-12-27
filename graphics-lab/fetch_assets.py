import json,pathlib,urllib.request,urllib.parse,base64
root=pathlib.Path(__file__).parent
def get(url):
    print("GET",url,flush=True)
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'TableGamesGraphicsLab/1.0'}),timeout=90) as r:return r.read()
    except Exception as e:raise RuntimeError(f'{url}: {e}') from e
def entries(node):
    if isinstance(node,dict):
        if isinstance(node.get('url'),str):yield node['url']
        for v in node.values():yield from entries(v)
    elif isinstance(node,list):
        for v in node:yield from entries(v)
def save(url,path):
    data=get(url)
    if not data or data.lstrip().startswith(b'<'):raise ValueError('Invalid binary '+url)
    path.write_bytes(data)
def pick(files,key):
    for res in ('2k','1k','4k'):
        for u in entries(files.get(key,{}).get(res,{})):
            if u.lower().endswith(('.jpg','.png','.webp')):return u
catalog=json.loads(get('https://api.polyhaven.com/assets?t=models'))
report=[]
for a in json.loads((root/'assets.json').read_text()):
    try:
        id=a['id'] if a['id'] in catalog else next(k for k,v in catalog.items() if v.get('name','').lower()==a['query'].lower())
        files=json.loads(get('https://api.polyhaven.com/files/'+id))
        entry=files['gltf']['1k']['gltf'];url=entry['url']
        dest=root/'assets'/a['id'];dest.mkdir(parents=True,exist_ok=True)
        model=json.loads(get(url));deps=list(entries(entry.get('include',{})))+list(entries(files))
        for section in ('buffers','images'):
            for i,item in enumerate(model.get(section,[])):
                uri=item.get('uri','')
                if not uri or uri.startswith('data:'):continue
                basename=pathlib.PurePosixPath(urllib.parse.unquote(uri)).name
                candidates=[u for u in deps if pathlib.PurePosixPath(urllib.parse.unquote(urllib.parse.urlparse(u).path)).name==basename]
                candidates.append(urllib.parse.urljoin(url,uri))
                name=section+str(i)+pathlib.PurePosixPath(basename).suffix
                for candidate in dict.fromkeys(candidates):
                    try:save(candidate,dest/name);break
                    except Exception as e:print(e)
                else:raise RuntimeError('Missing dependency '+uri)
                item['uri']=name
        maps={}
        for key,prop in [('diff','baseColorTexture'),('nor_gl','normalTexture'),('rough','roughnessTexture')]:
            u=pick(files,key)
            if u:
                name=key+pathlib.PurePosixPath(urllib.parse.urlparse(u).path).suffix
                save(u,dest/name);maps[key]=name
        (dest/'maps.json').write_text(json.dumps(maps))
        count=sum('baseColorTexture' in m.get('pbrMetallicRoughness',{}) for m in model.get('materials',[]))
        if not count and not maps.get('diff'):raise RuntimeError('No base color texture in glTF or API')
        (dest/'model.gltf').write_text(json.dumps(model))
        report.append({'id':id,'source':'https://polyhaven.com/a/'+id,'license':'CC0','status':'downloaded','textured_materials':count,'maps':maps})
    except Exception as e:report.append({'id':a['id'],'status':'failed','error':str(e)})
try:
    cat=json.loads(get('https://api.polyhaven.com/assets?t=textures'))
    ids=list(cat);id=next((k for k in ids if 'cherry' in k.lower()),None) or next((k for k in ids if k=='wood_table_001'),None) or next(k for k in ids if 'wood' in k and ('plank' in k or 'table' in k))
    files=json.loads(get('https://api.polyhaven.com/files/'+id));dest=root/'assets'/'table-surface';dest.mkdir(parents=True,exist_ok=True);maps={}
    for key in ('diff','nor_gl','rough'):
        u=pick(files,key)
        if u:
            name=key+pathlib.PurePosixPath(urllib.parse.urlparse(u).path).suffix;save(u,dest/name);maps[key]=name
    if 'diff' not in maps:raise RuntimeError('Missing wood diffuse')
    (dest/'maps.json').write_text(json.dumps({'id':id,**maps}));report.append({'id':id,'status':'downloaded','license':'CC0','maps':maps})
except Exception as e:report.append({'id':'table-surface','status':'failed','error':str(e)})
(root/'asset-report.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
if any(a['status']=='failed' for a in report):raise SystemExit(1)
