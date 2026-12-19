import json
PREFIX='SMARTCHEF_JSON_V1\n'
def unique(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError('duplicate key')
        result[k]=v
    return result
def validate(raw):
    if not isinstance(raw,str) or len(raw)>30000: raise ValueError('invalid response')
    d=json.loads(raw,object_pairs_hook=unique)
    if not isinstance(d,dict) or set(d)!={'title','ingredients','steps'}: raise ValueError('invalid keys')
    def valid(s,n): return isinstance(s,str) and bool(s.strip()) and len(s)<=n
    if not valid(d['title'],120): raise ValueError('title')
    for k,count,size in [('ingredients',24,200),('steps',12,1200)]:
        a=d[k]
        if not isinstance(a,list) or not 1<=len(a)<=count or not all(valid(s,size) for s in a): raise ValueError(k)
    return d
def encode(d):
    raw=json.dumps(d,ensure_ascii=False); validate(raw); return PREFIX+raw
def decode(s):
    if not isinstance(s,str) or not s.startswith(PREFIX): return None
    try: return validate(s[len(PREFIX):])
    except ValueError: return None
