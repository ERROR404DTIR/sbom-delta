import argparse,json,sys

def components(doc):
    items=doc.get('components',doc.get('packages'))
    if not isinstance(items,list): raise ValueError('expected components or packages array')
    out={}
    for x in items:
        name=x.get('name');version=x.get('versionInfo',x.get('version',''))
        if not name: raise ValueError('component without name')
        key=(name,version)
        if key in out: raise ValueError('duplicate component: '+str(key))
        out[key]=x
    return out

def compare(a,b):
    x,y=components(a),components(b)
    return {'added':[y[k] for k in sorted(y.keys()-x.keys())],'removed':[x[k] for k in sorted(x.keys()-y.keys())],'common':len(x.keys()&y.keys())}

def main():
    p=argparse.ArgumentParser();p.add_argument('before');p.add_argument('after');p.add_argument('--json',action='store_true');a=p.parse_args()
    try:
        with open(a.before,encoding='utf8') as f: x=json.load(f)
        with open(a.after,encoding='utf8') as f: y=json.load(f)
        r=compare(x,y);print(json.dumps(r,indent=2));return 0
    except (OSError,ValueError,json.JSONDecodeError) as e: print('error:',e,file=sys.stderr);return 2
if __name__=='__main__': raise SystemExit(main())