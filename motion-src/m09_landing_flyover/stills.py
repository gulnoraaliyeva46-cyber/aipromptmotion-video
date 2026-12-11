import sys,os
from playwright.sync_api import sync_playwright
html=os.path.abspath(sys.argv[1]);out=sys.argv[2];ts=[float(x) for x in sys.argv[3].split(',')]
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]);pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.on("pageerror",lambda e:print("ERR:",e));pg.on("console",lambda m:print("LOG:",m.text))
    pg.goto("file://"+html);pg.evaluate("window.ready")
    for t in ts:
        pg.evaluate(f"window.seek({t})");pg.screenshot(path=f"{out}/t{t:05.2f}.jpg",type="jpeg",quality=80)
    b.close()
