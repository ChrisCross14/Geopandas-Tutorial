# MovingPandas Tutorial

## University of Graz - Department of Geography and Regional Science  
GIS 2 – Winter Semester 2026/27



This tutorial uses GPS points and timestamps to show how your speed varies along a route. All you need is a GPX file with timestamps. Use the included data or save it as `Route.gpx` next to the scripts to make your own cheap Strava version ;)

- `GeoPandas.py` uses GeoPandas to plot a simple route and visualize it with a basemap.
- `MovingPandas.py` calculates speed between GPS points and colors the route by speed. It also opens an interactive map with a basemap in your browser.

## How to run

Clone this repository and open the project folder in VS Code. Then run `git pull` in the VS Code terminal to get the latest version.

Install the project dependencies:

```bash
uv sync
```

Plot the route with GeoPandas:

```bash
uv run python GeoPandas.py
```

Plot MovingPandas and open the interactive map in your browser:

```bash
uv run python MovingPandas.py
```
