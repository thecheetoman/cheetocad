import gzip
import hashlib
import json
import tkinter as tk
from tkinter import filedialog
from pathlib import Path
#           v change this to change split file chunk size, in megabytes
chunk = int(10 * 1024 * 1024)
compressionLevel = 9 # 0-9 compression value

# loader that takes files and then just merges them and iframes that in so that i can bypass the github 100 mb limit
loader = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__title__</title>
<style>
  html, body { margin: 0; height: 100%; overflow: hidden; font-family: system-ui, sans-serif; }
  #status { position: absolute; inset: 0; display: grid; place-content: center; }
  iframe { width: 100%; height: 100%; border: 0; display: block; }
</style>
</head>
<body>
<div id="status">Loading model...</div>
<script>
const parts = __parts__;

async function load() {
  const status = document.getElementById("status");

  let done = 0;
  const buffers = await Promise.all(parts.map(async name => {
    const response = await fetch(name);
    if (!response.ok) throw new Error(name + " returned " + response.status);
    const buffer = await response.arrayBuffer();
    status.textContent = "loading model " + (++done) + " of " + parts.length;
    return buffer;
  }));

  status.textContent = "opening model";
  const stream = new Blob(buffers).stream().pipeThrough(new DecompressionStream("gzip"));
  const bytes = await new Response(stream).arrayBuffer();

  const frame = document.createElement("iframe");
  frame.title = "edrawings split file viewer";
  frame.allowFullscreen = true;
  frame.src = URL.createObjectURL(new Blob([bytes], { type: "text/html" }));
  frame.onload = () => status.remove();
  document.body.appendChild(frame);
}

load().catch(error => {
  document.getElementById("status").textContent = "couldn't load model, error: " + error.message;
});
</script>
</body>
</html>
"""

# file loading
root = tk.Tk()
root.withdraw()
filePath = filedialog.askopenfilename(title="Select a file", filetypes=[("edrawing HTML files", "*.html;*.htm")])
cad = Path(filePath)
print(cad)

#output stuff
outputFolder = cad.with_name(cad.stem + "Split")
outputFolder.mkdir(parents=True, exist_ok=True)

#delete old files
for old in outputFolder.glob("part-*.bin"):
    old.unlink()

# read the html file
originalCad = cad.read_bytes()

#literlaly what the variable is called. These are just useless buttons in the UI and colors that need to be darkened
itemsToHide = ["edrawings-logo-block", "edrawings-button-animate", "edrawings-button-languages", "edrawings-button-help", "edrawings-print", "edrawings-button-sheet-tree", "edrawings-button-layer-control", "edrawings-button-annot-control", "edrawings-button-markup", "edrawings-button-tables-control", "edrawings-button-debug"]
itemsToDarken = ["#edrawings-top-bar-content>*", "#edrawings-left-bar>*", "#edrawings-config-bar>*", "#WaitBanner", "#TimeoutBanner", ".edrawings-submenu", ".edrawings-hud-menu", "#edrawings-shortcut-menu", "#edrawings-dialog-panel"]

#new background rgb values also used to swap the color of of the itemsToDarken
backgroundColor = "43,44,49"

# create a chunk of CSS that will override the horrible white mode from edrawings
bgCSS = (
    ",".join("#" + item for item in itemsToHide) + "{display:none!important}\n"
    f"#edrawings-viewer.edrawings-viewer-regular{{background-color:rgb({backgroundColor})}}\n"
    f"#edrawings-top-bar-content,#edrawings-left-bar,#edrawings-config-bar{{background-color:rgba({backgroundColor},.8)}}\n"
    + ",".join(itemsToDarken) + "{filter:invert(.9) hue-rotate(180deg)}"
)

patchedCad = originalCad.replace(b"</head>", f"<style>\n{bgCSS}\n</style>\n</head>".encode(), 1)
#compress the data
compressedCad = gzip.compress(patchedCad, compressionLevel)

# generate a sha256 code to put in filename, forces browser to fetch latest version instead of using cache if the cad changed, limit to 8 chars 
sha256 = hashlib.sha256(originalCad).hexdigest()[:8]

splitNames = [] #store file names of split chunks

for number, start in enumerate(range(0, len(compressedCad), chunk), 1):
    name = "part-" + sha256 + "-" + str(number) + ".bin"
    (outputFolder / name).write_bytes(compressedCad[start:start + chunk])
    splitNames.append(name)

# replace title, and change the title of parts n stuff
title = cad.stem
fileName = title + "Loader.html"
web = loader.replace("__parts__", json.dumps(splitNames)).replace("__title__", title)
(outputFolder / fileName).write_text(web, encoding="utf-8")