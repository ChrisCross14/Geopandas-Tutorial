from pathlib import Path
import geopandas as gpd
import holoviews as hv
import matplotlib.pyplot as plt
import movingpandas as mpd
import pandas as pd
import webbrowser

# 1. Read the GPX track points from the same folder as this script.
project_folder = Path(__file__).resolve().parent
gdf = gpd.read_file(project_folder / "Route.gpx", layer="track_points")

# 2. Parse the timestamps in UTC and drop points without a valid time.
# Remove the timezone marker after conversion so MovingPandas can use the times.
gdf["time"] = pd.to_datetime(gdf["time"], utc=True, errors="coerce").dt.tz_localize(None)
gdf = gdf.dropna(subset=["time"])

print("Number of points with a valid timestamp:", len(gdf))
print(gdf[["time", "geometry"]].head())

# 3. Combine positions and timestamps into a trajectory.
trajectory = mpd.Trajectory(gdf, traj_id="my_track", t="time")

# 4. Calculate speed from the distance and elapsed time between GPS points.
trajectory.add_speed(name="speed_kmh", units=("km", "h"))
print(trajectory.df[["speed_kmh", "geometry"]].head())

# 5. Summarize the trajectory.
# For GPX coordinates in WGS 84, get_length() returns meters by default.
length_km = trajectory.get_length() / 1000

print(f"Route length: {length_km:.2f} km")
print("Duration:", trajectory.get_duration())
print("Start:", trajectory.get_start_location())
print("End:", trajectory.get_end_location())

# 6. Plot the route segments and color them by speed.
ax = trajectory.plot(
    column="speed_kmh",
    cmap="viridis",
    legend=True,
    legend_kwds={"label": "Speed (km/h)"},
    figsize=(10, 8),
)
ax.set_title("MovingPandas Trajectory – Speed")
ax.set_axis_off()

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

# 7. Create the interactive speed map with an Austrian basemap.
hv.extension("bokeh")

interactive_map = trajectory.hvplot(
    c="speed_kmh",
    cmap="viridis",
    colorbar=True,
    line_width=5,
    tiles=austria_basemap,
    geo=True,
    width=800,
    height=600,
)

# Save the interactive map as HTML and open it in the browser.
map_path = project_folder / "movingpandas_speed_map.html"
hv.save(interactive_map, str(map_path), backend="bokeh")
webbrowser.open(map_path.as_uri())

# Display the static Matplotlib figure.
plt.show()