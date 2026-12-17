import base64,zlib,json,re
def load(p='belt balancing blueprint book.txt'):
    s=open(p).read().strip()
    return json.loads(zlib.decompress(base64.b64decode(s[1:])))
def flat(b,path=()):
    if 'blueprint_book' in b:
        bb=b['blueprint_book']
        for x in bb.get('blueprints',[]): yield from flat(x,path+(bb.get('label',''),))
    elif 'blueprint' in b: yield path,b['blueprint']
