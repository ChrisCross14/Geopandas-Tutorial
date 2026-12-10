# MovingPandas Tutorial

## University of Graz - Department of Geography and Regional Science  
GIS 2 – Winter Semester 2026/27



This tutorial uses GPS points and timestamps to show how your speed varies along a route. All you need is a GPX file with timestamps. Use the included data or save it as `Route.gpx` next to the scripts to make your own cheap Strava version ;)

- `Standard.py` uses GeoPandas to plot the route and calculate its length.
- `MovingPandas.py` calculates speed between GPS points and colors the route by speed. It also opens an interactive map with a basemap in your browser.

## How to run

Open the project folder in VS Code and install the required packages in the terminal:

```bash
python3 -m pip install geopandas matplotlib movingpandas hvplot geoviews
```

Just Run the examples and get your interactive map:

```bash
python3 Standard.py
python3 MovingPandas.py
```
