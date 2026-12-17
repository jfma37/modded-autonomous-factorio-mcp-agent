import json,glob,os,collections,sys
OUT=__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..")
F=json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "feeds2.json")))
rows=[json.load(open(f)) for f in sorted(glob.glob(OUT+"/rows/row_*.json"))]
ct=json.load(open(OUT+"/chain_types.json"))
def dget(d,k): 
    return d[str(k)] if isinstance(d,dict) else d[k-1]
print(len(rows),"rows; brains per minute:",[rows[i]["brains"]-(rows[i-1]["brains"] if i else 671) for i in range(len(rows))])
