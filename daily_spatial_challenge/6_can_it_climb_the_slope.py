# A delivery robot is navigating an outdoor environment. Its terrain map indicates that the ground ahead is sloping.
# The robot has a maximum permitted slope of 12%. It needs to determine whether the slope is safe to traverse.

# slope - rate of change in elevation relative to horizontal distance commonly expressed as a percentage :)
# slope % = vertical_change / horizontal_distance * 100

# A 10% slope is not a 10-degree slope, they are different measurements

def assess_slope(start_elevation:float, end_elevation:float, horizontal_distance:float):
    """Returns a classification and slope depending on whether the slope is safe or unsafe for the robot to climb"""
    if horizontal_distance <= 0:
        raise ValueError ("You have not moved")
    change_in_elevation = end_elevation - start_elevation
    slope = abs(change_in_elevation / horizontal_distance * 100)
    if slope > 12:
        return "Too Steep", slope
    return "Traversable", slope

# check, slope_percentage = assess_slope(120, 120.4, 5)
check, slope_percentage = assess_slope(120, 121, 5)
# check, slope_percentage = assess_slope(120.5, 120, 0)

print(f"{check}, {slope_percentage:.2f}%")
