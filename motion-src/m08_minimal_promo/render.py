# usage: python3 render.py reel.html outdir DUR [nseg]
import base64, subprocess, os, sys
from playwright.sync_api import sync_playwright
html=os.path.abspath(sys.argv[1]);out=sys.argv[2];DUR=float(sys.argv[3]);NS=int(sys.argv[4]) if len(sys.argv)>4 else 6
os.makedirs(out,exist_ok=True);NF=int(round(DUR*30));cuts=[NF*i//NS for i in range(NS+1)]
def seg(s):
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files","--disable-web-security"]);pg=b.new_page(viewport={"width":1080,"height":1920})
        pg.on("pageerror", lambda e: print("ERR:", e))
        pg.goto("file://"+html);pg.evaluate("window.ready")
        tmp=f"{out}/s{s}.tmp.mp4";fin=f"{out}/s{s}.mp4"
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-",
            "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r","30",tmp],stdin=subprocess.PIPE)
        for f in range(cuts[s],cuts[s+1]):
            d=pg.evaluate(f"window.frame({f/30},0.93)");ff.stdin.write(base64.b64decode(d.split(',')[1]))
        ff.stdin.close()
        if ff.wait()==0: os.replace(tmp,fin); print("seg",s,"ok",flush=True)
        b.close()
if __name__=="__main__":
    from multiprocessing import Pool
    with Pool(min(NS,os.cpu_count() or 2)) as pool: pool.map(seg,range(NS))
    open(f"{out}/list.txt","w").write("".join(f"file 's{s}.mp4'\n" for s in range(NS)))
