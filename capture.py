import os, subprocess, sys, time
from PIL import Image

BASE = os.path.expanduser("~/workspace/makefun/soccer/frozen-lake")
os.chdir(BASE)

# start a local static server
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8931"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.path.expanduser(
            "~/.cache/ms-playwright/chromium-1148/chrome-linux/chrome"),
            args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1280, "height": 720})
        for n in (1, 2, 3, 4):
            pg.goto(f"http://127.0.0.1:8931/index.html?shot={n}&still=1")
            pg.wait_for_timeout(2500)
            png = f"/tmp/fl-shot{n}.png"
            pg.screenshot(path=png)
            im = Image.open(png).convert("RGB")
            out = f"screenshots/{n}-{'cover' if n==1 else 'slide' if n==2 else 'goal' if n==3 else 'trophy'}.jpg"
            q = 82
            while q >= 50:
                im.save(out, "JPEG", quality=q, optimize=True)
                if os.path.getsize(out) <= 256 * 1024:
                    break
                q -= 8
            print(out, os.path.getsize(out), "bytes, q=", q, im.size)
        b.close()
finally:
    srv.terminate()
print("CAPTURE DONE")
