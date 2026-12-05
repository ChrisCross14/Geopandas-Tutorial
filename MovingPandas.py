from pathlib import Path
import geopandas as gpd
import holoviews as hv
import matplotlib.pyplot as plt
import movingpandas as mpd
import pandas as pd
import webbrowser

#read the GPX track points from the same folder as this script.
gpx_path = Path(__file__).resolve().parent / "Route.gpx"
gdf = gpd.read_file(gpx_path, layer="track_points")

#convert timestamps to UTC so we can calculate elapsed time between GPS points
#remove GPS Points without a valid timestamp
gdf["time"] = pd.to_datetime(gdf["time"], utc=True, errors="coerce").dt.tz_localize(None)
gdf = gdf.dropna(subset=["time"])

print("Number of points with a valid timestamp:", len(gdf))
print(gdf[["time", "geometry"]].head())

#create a trajectory from the GPS points using their timestamps
trajectory = mpd.Trajectory(gdf, traj_id="my_track", t="time")

#calculate speed from the distance and elapsed time between GPS points
trajectory.add_speed(name="speed_kmh", units=("km", "h"))
print(trajectory.df[["speed_kmh", "geometry"]].head())

#summarize the trajectory to get information
length_km = trajectory.get_length() / 1000

print(f"Route length: {length_km:.2f} km")
print("Duration:", trajectory.get_duration())
print("Start:", trajectory.get_start_location())
print("End:", trajectory.get_end_location())

#plot the route segments
ax = trajectory.plot( column="speed_kmh",
    cmap="RdYlGn_r",
    linewidth=4,
    legend=True,
    legend_kwds={"label": "Speed (km/h)"},
    figsize=(10, 8),)

ax.set_title("MovingPandas - Skitour Visualization")
ax.set_axis_off()



#add basemap for better visualization
from xyzservices import TileProvider

austria_basemap = TileProvider(
    name="basemap.at",
    url=(
        "https://mapsneu.wien.gv.at/basemap/geolandbasemap/"
        "normal/google3857/{z}/{y}/{x}.png"
    ),
    attribution="© basemap.at",
    max_zoom=19,
)

#create interactive
hv.extension("bokeh")

interactive_map = trajectory.hvplot(
    c="speed_kmh",
    cmap="YlOrRd",
    colorbar=True,
    line_width=4,
    tiles=austria_basemap,
    geo=True,
    width=800,
    height=600,
)

#save interactive map as HTML and open it in the browser
map_path = gpx_path.parent / "movingpandas_speed_map.html"
hv.save(interactive_map, str(map_path), backend="bokeh")
webbrowser.open(map_path.as_uri())

plt.show()