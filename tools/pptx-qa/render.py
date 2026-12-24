"""Render to a NEW output directory; never assert visual acceptance."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from pptx import Presentation

def render(deck, output):
    deck, output = deck.resolve(), output.resolve()
    count = len(Presentation(deck).slides)
    digest = hashlib.sha256(deck.read_bytes()).hexdigest()
    output.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(["soffice", f"-env:UserInstallation={Path(profile).as_uri()}",
                        "--headless", "--convert-to", "pdf", "--outdir", str(output), str(deck)],
                       check=True, timeout=180)
    pdf = output / (deck.stem + ".pdf")
    if not pdf.is_file():
        raise RuntimeError("PDF conversion produced no output")
    subprocess.run(["pdftoppm", "-png", "-r", "150", str(pdf), str(output/"slide")],
                   check=True, timeout=180)
    pages = list(output.glob("slide-*.png"))
    if len(pages) != count:
        raise RuntimeError(f"Expected {count} pages, rendered {len(pages)}")
    result = {"status":"REVIEW_REQUIRED", "deck_sha256":digest, "pages":count,
              "visual_verified":False}
    (output/"render-manifest.json").write_text(json.dumps(result,indent=2)+"\n")
    return result

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("deck", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    print(json.dumps(render(a.deck,a.output),indent=2))
