import base64, subprocess, os, sys
from playwright.sync_api import sync_playwright
CUTS=[0,45,105,165,225,285,345,450]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.on("pageerror", lambda e: print("ERR:", e))
    pg.goto("file:///home/claude/reel/reel.html");pg.evaluate("window.ready")
    for s in range(7):
        tmp=f"scenes/s{s}.tmp.mp4";out=f"scenes/s{s}.mp4"
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-",
            "-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-r","30",tmp],stdin=subprocess.PIPE)
        for f in range(CUTS[s],CUTS[s+1]):
            d=pg.evaluate(f"window.frame({f/30},0.93)")
            ff.stdin.write(base64.b64decode(d.split(',')[1]))
        ff.stdin.close()
        if ff.wait()==0: os.replace(tmp,out); print("scene",s,"ok",flush=True)
    b.close()
