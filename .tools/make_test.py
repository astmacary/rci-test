import json, os, re, shutil, sys
SRC, DST = sys.argv[1], sys.argv[2]
ids = json.load(open(sys.argv[3]))
APPS = {"serve":"serve","productions":"rci-productions","security":"rci-security","ushers":"rci-ushers","worship-arts":"rci-worship-arts","armor-bearers":"rci-armor-bearers","greeters":"rci-greeters","marriage":"rci-marriage"}
SITES = {"/sites/RCIUsherDept.-UsherSchedule":"/sites/RCITest-Ushers","/sites/RCIServe":"/sites/RCITest-Serve","/sites/RCIProductions":"/sites/RCITest-Productions","/sites/RCISecurity":"/sites/RCITest-Security","/sites/RCIArmorBearers":"/sites/RCITest-ArmorBearers","/sites/RCIGreeters":"/sites/RCITest-Greeters","/sites/RCIMusicDept":"/sites/RCITest-Worship","/sites/RCIMarriage":"/sites/RCITest-Marriage"}
SKIP = {".git","node_modules","push-server","test","tests"}
BANNER = '<div id="rci-test-banner" style="position:fixed;left:0;right:0;bottom:0;z-index:2147483647;background:#F26B0F;color:#fff;font:700 12px/1.2 system-ui,sans-serif;text-align:center;padding:4px 6px calc(4px + env(safe-area-inset-bottom));letter-spacing:.08em;pointer-events:none">TEST — practice data, nothing is sent</div>'
def tx(text, folder, name):
    for a,b in SITES.items(): text = text.replace(a, b)
    for o,n in ids.items(): text = text.replace(o, n)
    for f, repo in APPS.items():
        if repo != "serve":
            text = text.replace("/"+repo+"/", "/rci-test/"+f+"/")
    text = text.replace("astmacary.github.io/?", "astmacary.github.io/rci-test/serve/?")
    if folder == "serve":
        text = text.replace('location.origin + "/"', 'location.origin + "/rci-test/serve/"')
        text = text.replace('scope: "/"', 'scope: "./"')
    # hub links "/" in team-switch & serve-menu -> test hub
    if name in ("team-switch.js","serve-menu.js"):
        text = text.replace('href="/"', 'href="/rci-test/serve/"').replace('row("/",', 'row("/rci-test/serve/",')
    if name == "push-config.js":
        text = re.sub(r'"appId":"[^"]+"', '"appId":"rci-test"', text)
    text = text.replace('const pushApp = "rci-marriage"', 'const pushApp = "rci-test"')
    if name == "sw.js":
        text = re.sub(r'CACHE = "rci-', 'CACHE = "rci-test-', text)
    if name == "manifest.webmanifest":
        m = json.loads(text); m["name"] = "TEST " + m["name"]; m["short_name"] = "TEST " + m.get("short_name", m["name"])
        m["theme_color"] = "#F26B0F"; text = json.dumps(m, indent=2, ensure_ascii=False)
    if name == "index.html":
        text = re.sub(r"<title>(.*?)</title>", r"<title>TEST \1</title>", text, count=1)
        text = re.sub(r'(apple-mobile-web-app-title" content=")', r"\1TEST ", text)
        text = re.sub(r"(<body[^>]*>)", lambda m: m.group(1)+BANNER, text, count=1)
    return text
if os.path.exists(DST):
    for e in os.listdir(DST):
        if e in APPS: shutil.rmtree(os.path.join(DST, e))
for f, repo in APPS.items():
    s = os.path.join(SRC, repo)
    for root, dirs, files in os.walk(s):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for fn in files:
            if fn.endswith(".md") and root == s: continue
            sp = os.path.join(root, fn); dp = os.path.join(DST, f, os.path.relpath(sp, s))
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            if fn.endswith((".html",".js",".webmanifest",".json",".css")):
                open(dp,"w").write(tx(open(sp).read(), f, fn))
            else: shutil.copy2(sp, dp)
