import os,json,urllib.request,urllib.parse
KEY=os.environ.get("ZEFFY_API_KEY","")
if not KEY: raise SystemExit("Missing ZEFFY_API_KEY")
ID="154ec7cb-1adf-453d-a23b-e4a256b6d8e6"
def get(path,params={}):
    url="https://api.zeffy.com/api/v1/"+path+"?"+urllib.parse.urlencode(params)
    req=urllib.request.Request(url,headers={"Authorization":"Bearer "+KEY,"Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=30) as r: return json.load(r)
def shape(v,depth=0):
    if depth>5: return type(v).__name__
    if isinstance(v,dict): return {k:shape(x,depth+1) for k,x in v.items()}
    if isinstance(v,list): return [shape(v[0],depth+1)] if v else []
    return type(v).__name__
campaign=get("campaigns/"+ID)
page=get("payments",{"campaign":ID,"status":"succeeded","limit":10})
print("Campaign response field structure:",json.dumps(shape(campaign)))
print("Payments response field structure:",json.dumps(shape(page)))
print("Authorization and campaign query succeeded. No private values printed.")
