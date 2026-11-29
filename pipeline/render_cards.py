"""Render hand-made diagram cards (HTML/SVG, 1920x1080) to PNG frames: no GPU, no AI artifacts.
Each projects/<name>/cards/<id>.html becomes <scene_dir>/<id>.png; card ids start with "d" (diagram).
Cards link ../../../assets/cards/card.css for the shared ByteSized look. Uses Node Playwright + Chromium.
usage: python pipeline/render_cards.py projects/<name> [--scene-dir scenes_qwen] [--only d065 d094]"""
import argparse, glob, json, os, subprocess
ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--scene-dir", default="scenes_qwen")
ap.add_argument("--only", nargs="*"); a = ap.parse_args()
out = os.path.join(a.proj, a.scene_dir); os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(os.path.join(a.proj, "cards", "*.html")))
if a.only: files = [f for f in files if os.path.basename(f)[:-5] in a.only]
jobs = [["file://" + os.path.abspath(f), os.path.abspath(os.path.join(out, os.path.basename(f)[:-5] + ".png"))] for f in files]
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [u,d] of %s){await p.goto(u);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:d});console.log('card',d);}await b.close();})();""" % json.dumps(jobs)
subprocess.run(["node", "-e", JS], check=True)
