import tkinter as tk
from tkinter import filedialog
from pathlib import Path

root = tk.Tk()
root.withdraw()
filePath = filedialog.askopenfilename(title="Select a file", filetypes=[("edrawing HTML files", "*.html;*.htm")])
cad = Path(filePath)

originalCad = cad.read_bytes()


#literlaly what the variable is called. These are just useless buttons in the UI and colors that need to be darkened
itemsToHide = ["edrawings-logo-block", "edrawings-button-animate", "edrawings-button-languages", "edrawings-button-help", "edrawings-print", "edrawings-button-sheet-tree", "edrawings-button-layer-control", "edrawings-button-annot-control", "edrawings-button-markup", "edrawings-button-tables-control", "edrawings-button-debug"]
itemsToDarken = ["#edrawings-top-bar-content>*", "#edrawings-left-bar>*", "#edrawings-config-bar>*", "#WaitBanner", "#TimeoutBanner", ".edrawings-submenu", ".edrawings-hud-menu", "#edrawings-shortcut-menu", "#edrawings-dialog-panel"]

#new background
backgroundColor = "43,44,49"

# create an injected chunk of CSS that will override the horrible white mode from edrawings
bgCSS = (
    ",".join("#" + item for item in itemsToHide) + "{display:none!important}\n"
    f"#edrawings-viewer.edrawings-viewer-regular{{background-color:rgb({backgroundColor})}}\n"
    f"#edrawings-top-bar-content,#edrawings-left-bar,#edrawings-config-bar{{background-color:rgba({backgroundColor},.8)}}\n"
    + ",".join(itemsToDarken) + "{filter:invert(.9) hue-rotate(180deg)}"
)

patchedCad = originalCad.replace(b"</head>", f"<style>\n{bgCSS}\n</style>\n</head>".encode(), 1)
newCad = cad.with_name(cad.stem + "_dark" + cad.suffix)
newCad.write_bytes(patchedCad)