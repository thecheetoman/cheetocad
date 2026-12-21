# cheetocad
A web based CAD portfolio showcasing my past CAD projects directly in your browser. Using eDrawings for CAD display and interaction, it eliminates the need for running resource intensive CAD software.
![image of website](readmePic1.png)
[Try it!](https://thecheetoman.github.io/cheetocad/)
## Features:
### JSON based project adding
 - Add a simple entry to a json file to add another project
 - Add images from jsdelivr and more
### eDrawings html and patcher script
 - Uses eDrawings html outputs and prepares them for the web
 - Dark mode
 - Unnecessary icons removed
 - GZip data compression to reduce wait times
 - Data splitting to split data into `.bin` files that are automatically recombined

## Local Setup
### Requirements
 - eDrawings 2026 Professional edition (Required to add more CAD projects)
 - Node.js 24 or newer
 - Python 3.12 or newer (no additional dependancies)
### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/thecheetoman/cheetocad.git
   cd cheetocad
   ```
2. Install npm
```
npm install
```

3. Run the site
```
npm run dev
```

You can now open the site at localhost:5137

## Adding a CAD project
1. Download or get your CAD project(full assembly) into a step file
2. Launch eDrawings and import the CAD
3. Save the `.easm` project file
4. Export as html `File -> Save As -> edrawings html file`. Save into the `public` folder of this repository.
5. Run patcher.py
```
python3 patcher.py
```
6. Select the html file you just exported
7. Add entry into `src/projects.json` in this format
```
{
    "title": "Project title here!",
    "description": "Description here",
    "image": "Link to your image, can be a jsdelivr or a direct reference to the image",
    "link": "The projectNameLoader.html file that patcher.py created + subdirectory"
  },
```
EX:
```
{
    "title": "gooberpad",
    "description": "Simple macropad made for the hackpad mission in hack club.",
    "image": "https://cdn.jsdelivr.net/gh/word9317/gooberPad/assets/cadRender.PNG",
    "link": "gooberPadSplit/gooberPadLoader.html"
  },
```
# AI use disclosure
AI was used to assist in parsing the huge eDrawings html files and returning what elements should be deleted or have their color flipped.