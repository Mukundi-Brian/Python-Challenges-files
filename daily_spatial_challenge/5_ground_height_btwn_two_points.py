# A mobile robot is traveling across uneven terrain. Its sensor measures the ground elevation at certain locations, but it doesn't have a measurement for every point along its route.
# Can it estimate the height of the ground between two known measurements?

# interpolation: (linear interpolation)
# z = z0 + (x - x0) / (x1 - x0) * (z1 - z0)
# Where:
#   x0, x1 - known horizontal positions
#   z0, z1 - known elevations
#   x - position you want an estimate
#   z - estimated elevation

# Each tuple represents: (distance_along_path, elevation)
measurement_1 = (2, 1)
measurement_2 = (8, 4)
measurement_3 = (1000, 12)
measurement_4 = (124, 15)

def estimate_height(position_1, position_2, position_to_interpolate):
    """Returns estimated elevation value at given position"""
    x_0, z_0 = position_1
    x_1, z_1 = position_2

    low, high = min(x_0, x_1), max(x_0, x_1)

    if x_0 == x_1:
        raise ValueError ("Cannot estimate using only one measurement")
    elif not low <= position_to_interpolate <= high:
        raise ValueError ("Cannot extrapolate only interpolate")
    
    estimated_elevation = z_0 + (position_to_interpolate - x_0) / (x_1 - x_0) * (z_1 - z_0)
    return estimated_elevation
    
print(estimate_height(measurement_2, measurement_1, 2))
