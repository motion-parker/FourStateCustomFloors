# Google Maps rank grid

Weekly check of where Four State Custom Floors shows up on Google Maps.
Folder name starts with "_" so it is not published on the website.

- `scan.js` searches Google Maps from a 7x7 grid (about 10 miles apart, centered near Noel) and records the rank.
- `draw.py` turns a scan into the heat map image.
- `results/<date>/` holds each week's raw results.

Searches: "tile contractor", "tile shower installation", "backsplash installation".

    node _rank-grid/scan.js "tile contractor" _rank-grid/results/2026-12-10
    python3 -I _rank-grid/draw.py _rank-grid/results/2026-12-10 tile-contractor "tile contractor" "Dec 10, 2026"
