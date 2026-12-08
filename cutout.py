import os
from PIL import Image
from rembg import remove, new_session

BASE = os.path.expanduser("~/workspace/makefun/soccer/frozen-lake")
A = os.path.join(BASE, "assets")
S = os.path.join(BASE, "sprites")
os.makedirs(S, exist_ok=True)
session = new_session("u2net")

# (source file, crop box in 1920x1280, out name)
CROPS = [
    ("media-generation-scene1-cover-0-9f7bec00-ca94-44d6-85e8-f23c186ef8bc.jpg",
     (560, 460, 1430, 1100), "arun-slide.png"),
    ("media-generation-scene2-slide-0-f4ea61ae-808b-4321-9725-3cc8e18be294.jpg",
     (990, 590, 1310, 850), "kai-red.png"),
    ("media-generation-scene2-slide-0-f4ea61ae-808b-4321-9725-3cc8e18be294.jpg",
     (1320, 410, 1620, 610), "bryn-blue.png"),
    ("media-generation-scene3-goal-0-12efaeec-4368-4465-ab33-520931f2eeca.jpg",
     (980, 520, 1620, 850), "keeper-dive.png"),
    ("media-generation-scene3-goal-0-12efaeec-4368-4465-ab33-520931f2eeca.jpg",
     (1580, 490, 1790, 650), "ball.png"),
]

for src, box, out in CROPS:
    im = Image.open(os.path.join(A, src)).convert("RGB").crop(box)
    cut = remove(im, session=session)
    cut.save(os.path.join(S, out))
    print(out, cut.size, "alpha>10:", sum(1 for p in cut.getchannel("A").getdata() if p > 10))
print("DONE")
