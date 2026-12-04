from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import LineString

# 1. Read the individual track points from the GPX file.
gpx_path = Path(__file__).resolve().parent / "Route.gpx"
gdf = gpd.read_file(gpx_path, layer="track_points")

# 2. Connect the points in track order to create a route line.
line = LineString(gdf.geometry.tolist())

# Store the line with the same coordinate system as the GPS points.
route = gpd.GeoDataFrame(geometry=[line], crs=gdf.crs)

# 3. Project the route to UTM Zone 33N to measure its length in meters.
# Divide by 1,000 to convert the length to kilometers.
route_projected = route.to_crs(epsg=32633)
length_km = route_projected.length.iloc[0] / 1000

print(f"Route length: {length_km:.2f} km")

# 4. Plot the route as a single line.
ax = route_projected.plot(figsize=(8, 8), linewidth=3)
ax.set_title("GPX Route with gepandas")
ax.set_axis_off()
plt.show()