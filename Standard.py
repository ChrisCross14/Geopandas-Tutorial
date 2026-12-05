from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import LineString

#read the GPX file and get points
gpx_path = Path(__file__).resolve().parent / "Route.gpx"
gdf = gpd.read_file(gpx_path, layer="track_points")

#connect the points in track order to create a route line
line = LineString(gdf.geometry.tolist())

#store the line with the same coordinate system as the GPS points
route = gpd.GeoDataFrame(geometry=[line], crs=gdf.crs)

#project the route to UTM Zone 33N (for measurement)
route_projected = route.to_crs(epsg=32633)
length_km = route_projected.length.iloc[0] / 1000

print(f"Route length: {length_km:.2f} km")

#plot the route as a line
ax = route_projected.plot(figsize=(8, 8), linewidth=3)
ax.set_title("GPX Route with gepandas")
ax.set_axis_off()
plt.show()