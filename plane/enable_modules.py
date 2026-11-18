import os, sys, json, urllib.request
PLANE=os.environ.get("ZS_PLANE_URL","https://devdevs-mac-mini-worker.tail908c18.ts.net:8443")
req=urllib.request.Request(f"{PLANE}/api/v1/workspaces/zerosum/projects/{sys.argv[1]}/", data=json.dumps({"module_view":True,"cycle_view":True}).encode(), method="PATCH", headers={"X-API-Key":os.environ["PLANE_API_KEY"],"Content-Type":"application/json"})
print(json.loads(urllib.request.urlopen(req,timeout=20).read()).get("module_view"))
