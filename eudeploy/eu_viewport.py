"""OpenAtlas EU viewport helpers (EU upgrade for leaflet-eu, BSD-2-Clause upstream)."""
import math

EU_EXTENT = {"south": 27.6, "west": -31.3, "north": 71.2, "east": 45.0}


def bounds_from_points(points):
    """Build Leaflet [[south, west], [north, east]] bounds from (lat, lng) pairs."""
    if not points:
        raise ValueError("points must not be empty")
    lats = [p[0] for p in points]
    lngs = [p[1] for p in points]
    return [[min(lats), min(lngs)], [max(lats), max(lngs)]]


def is_in_eu(bounds):
    """True if every corner of the bounds lies inside the EU extent."""
    (south, west), (north, east) = bounds
    if south > north or west > east:
        raise ValueError("inverted bounds")
    return (south >= EU_EXTENT["south"] and north <= EU_EXTENT["north"]
            and west >= EU_EXTENT["west"] and east <= EU_EXTENT["east"])


def clamp_to_eu(bounds):
    """Clamp bounds to the EU extent."""
    (south, west), (north, east) = bounds
    if south > north or west > east:
        raise ValueError("inverted bounds")
    return [[max(south, EU_EXTENT["south"]), max(west, EU_EXTENT["west"])],
            [min(north, EU_EXTENT["north"]), min(east, EU_EXTENT["east"])]]


def zoom_for_bounds(bounds, view_width_px=1024, tile_size=256):
    """Approximate Web Mercator zoom that fits the longitude span in the viewport."""
    (south, west), (north, east) = bounds
    if south > north or west > east or view_width_px <= 0:
        raise ValueError("invalid bounds or width")
    span = east - west
    if span <= 0:
        return 18
    z = int(math.floor(math.log2(360.0 * view_width_px / (span * tile_size))))
    return max(0, min(18, z))
