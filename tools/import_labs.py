"""Copy labs that are built elsewhere into public/labs/ (static, ready to deploy with the site).

    python tools/import_labs.py            (from the repo root)

- simready-leaves: the SimReady leaf assets viewer + the Isaac Sim falling-leaves replay, from the Small worlds
  site (usd2three/out/leafsnap). Their Small worlds back-link block (<!--site-nav-->...<!--/site-nav-->) is removed
  and links that pointed at the Small worlds landing page go to this site's home instead. Scans: LeafSnap30
  (Zenodo 10.5281/zenodo.5061353, CC BY 4.0) - credited on both pages.
- simready-forklift: 'assets as code', usd2three/out/forklift (one HTML file), same nav stripping.
- forklift-physics: the same forklift driven with MuJoCo WASM physics, usd2three/out/forklift_physics (one HTML file).
- duck-sweater, try-on, escalator: live cloth scenes and the G1 escalator ride from Small worlds (usd2three/out/scenes/<name>, one HTML file each).
- rotor-line: the motor rotor assembly line as code, usd2three/out/rotor_line (index.html only).
- steering-wheel: the SimReady steering wheel with working buttons, thumb wheels and paddles (MuJoCo WASM),
  usd2three/out/steering_wheel (index.html only).
- towel-fold: a Franka folds a SimReady towel into a basket, a Newton cloth run replayed,
  usd2three/out/towel_fold (one HTML file).
Banana Boolean has its own publisher: personal-projects/banana-web/publish.py taowenjin.
"""
import os
import re
import shutil

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_LEAVES = r"D:\Wenjin\content\linkedin\usd2three\out\leafsnap"
SRC_THUMB = r"D:\Wenjin\content\linkedin\usd2three\out\thumbs\wb_leafsnap.jpg"
SRC_THUMB_FALL = r"D:\Wenjin\content\linkedin\usd2three\out\thumbs\wb_leafsnap_fall.jpg"
SRC_FORKLIFT = r"D:\Wenjin\content\linkedin\usd2three\out\forklift"
SRC_THUMB_FORKLIFT = r"D:\Wenjin\content\linkedin\usd2three\out\thumbs\wb_forklift_cover.jpg"   # usd2three/tools/forklift_cover.py: screenshot + "25 MB -> 0.5 MB"
SRC_FORKLIFT_PHYS = r"D:\Wenjin\content\linkedin\usd2three\out\forklift_physics"
SRC_THUMB_FORKLIFT_PHYS = r"D:\Wenjin\content\linkedin\usd2three\out\thumbs\wb_forklift_physics.jpg"
SRC_SCENES = r"D:\Wenjin\content\linkedin\usd2three\out\scenes"
SRC_THUMBS = r"D:\Wenjin\content\linkedin\usd2three\out\thumbs"


def strip_nav(s):
    return re.sub(r"<!--site-nav-->.*?<!--/site-nav-->\n?", "", s, flags=re.S)


def thumb(src, name):
    Image.open(src).convert("RGB").resize((960, 540), Image.LANCZOS).save(
        os.path.join(ROOT, "public", "labs", "thumbs", name + ".jpg"), quality=84, optimize=True, progressive=True)


def one_page(src, src_thumb, name, home='../index.html', keep_nav=False):
    """keep_nav: the Small worlds nav block also carries the phone sound fix, the touch hints and the CSS that hides
    keyboard hints on phones, so scenes that need those keep it; only the back link is pointed at this site."""
    dst = os.path.join(ROOT, "public", "labs", name)
    os.makedirs(dst, exist_ok=True)
    s = open(os.path.join(src, "index.html"), encoding="utf-8").read()
    if keep_nav:
        for a, b in (('aria-label="Back to all worlds">&#8592; Small worlds</a>', 'aria-label="Back to taowenjin.com">&#8592; Wenjin Tao</a>'),):
            assert s.count(a) == 1, name
            s = s.replace(a, b)
    else:
        s = strip_nav(s)
        assert "site-nav" not in s
    s = s.replace(f'href="{home}"', 'href="/"')
    s = s.replace(" \u00b7 Small worlds</title>", "</title>", 1)
    assert home not in s, name
    open(os.path.join(dst, "index.html"), "w", encoding="utf-8", newline="\n").write(s)
    thumb(src_thumb, name)
    print(f"{name}: {os.path.getsize(os.path.join(dst, 'index.html')) / 1e6:.2f} MB -> {dst}")


def forklift():
    """Assets as code: the SimReady forklift (a 25 MB USD asset) rebuilt as one ~0.5 MB HTML page."""
    one_page(SRC_FORKLIFT, SRC_THUMB_FORKLIFT, "simready-forklift")


def forklift_physics():
    """The same forklift driven in the browser: MuJoCo WASM, takes a pallet off a rack."""
    one_page(SRC_FORKLIFT_PHYS, SRC_THUMB_FORKLIFT_PHYS, "forklift-physics")


def scenes():
    """Small worlds scenes: the Microduck's knitted sweater, the try-on room (patterns sewn and draped in the
    browser), and the Unitree G1 riding an escalator of 56 step bodies (MuJoCo)."""
    for scene, thumb_name, name in (("duck_sweater", "duck_sweater", "duck-sweater"), ("tryon", "tryon", "try-on"),
                                    ("escalator", "wb_escalator", "escalator")):
        one_page(os.path.join(SRC_SCENES, scene), os.path.join(SRC_THUMBS, thumb_name + ".jpg"), name, home="../../index.html", keep_nav=True)


def rotor_line():
    """The rotor assembly line (a 17 MB animated USD) as one ~0.7 MB page: every part is code."""
    one_page(os.path.join(os.path.dirname(SRC_SCENES), "rotor_line"), os.path.join(SRC_THUMBS, "wb_rotor_line.jpg"), "rotor-line")


def steering_wheel():
    """SimReady steering wheel: press the buttons, roll the thumb wheels, pull the paddles (MuJoCo WASM)."""
    one_page(os.path.join(os.path.dirname(SRC_SCENES), "steering_wheel"), os.path.join(SRC_THUMBS, "wb_steering_wheel_cover.jpg"), "steering-wheel")


def towel_fold():
    """Towel fold: a Franka quarter-folds a SimReady towel and drops it in a basket (Newton VBD cloth, replayed)."""
    one_page(os.path.join(os.path.dirname(SRC_SCENES), "towel_fold"), os.path.join(SRC_THUMBS, "wb_towel_fold.jpg"), "towel-fold")


def leaves():
    dst = os.path.join(ROOT, "public", "labs", "simready-leaves")
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(os.path.join(SRC_LEAVES, "viewer_data"), os.path.join(dst, "viewer_data"))
    os.makedirs(os.path.join(dst, "fall"))
    for rel, home in (("index.html", "../index.html"), (os.path.join("fall", "index.html"), "../../index.html")):
        s = strip_nav(open(os.path.join(SRC_LEAVES, rel), encoding="utf-8").read())
        assert "site-nav" not in s, rel
        s = s.replace(f'href="{home}"', 'href="/"')                 # Small worlds landing -> this site's home
        open(os.path.join(dst, rel), "w", encoding="utf-8", newline="\n").write(s)
    thumb(SRC_THUMB, "simready-leaves")
    thumb(SRC_THUMB_FALL, "falling-leaves")
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(dst) for f in fs)
    print(f"simready-leaves: {size / 1e6:.1f} MB -> {dst}")


if __name__ == "__main__":
    leaves()
    forklift()
    forklift_physics()
    scenes()
    rotor_line()
    steering_wheel()
    towel_fold()
