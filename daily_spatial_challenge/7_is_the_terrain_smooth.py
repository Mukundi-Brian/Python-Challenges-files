# A mobile robot is exploring an outdoor environment. Its LiDAR sensor measures ground elevations at several points.
# The ground might have a gentle, even surface, or it might contain bumps and depressions. The robot needs a simple way to identify potentially rough terrain.

# Surface roughness - describes the small_scale variations in the height and texture of a surface relative to a reference surface

# Elevation is a simple indicator of surface unevenness, not a complete measure of terrain roughness, more advanced methods use additional statistics and spatial information
# elevation_range = z_max - z_min

smooth_terrain = [1.02, 1.05, 1.01, 1.08, 1.03]
rough_terrain = [1.00, 1.04, 1.22, 1.03, 0.98]
no_values_terrain = []
wrong_dt_terrain = ["Miam", "super", "tres bien"]
mixed_dt_terrain = ["Miam", 1.22, 0.8, "Meow"]

def assess_terrain(terrain:list):
    """Returns a tuple that contains classification of the terrain (Smooth or Rough) as well as the range"""
    allowed_data_types = {int, float}
    type_in_list = {type(data) for data in terrain}
    if not terrain:
        raise ValueError ("No terrain values to evaluate")
    elif not type_in_list.issubset(allowed_data_types):
        # return "Miiaaaaammmmm", None
        raise ValueError ("Wrong data type")

    highest_elevation = max(terrain)
    lowest_elevation = min(terrain)
    elevation_range = highest_elevation - lowest_elevation
    if elevation_range > 0.10:
        return "Rough", elevation_range
    return "Smooth", elevation_range

classification, elev_range = assess_terrain(smooth_terrain)
print(f"{classification}, {elev_range:.2f}")
# print(assess_terrain(wrong_dt_terrain))
