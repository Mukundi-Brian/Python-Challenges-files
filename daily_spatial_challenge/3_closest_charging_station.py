# An autonomous delivery robot is running low on battery. There are three charging stations nearby.
# The robot needs to calculate which station is closest so it can plan where to go.
# Objectives:
#   1. calculate distance between the two points
#   2. Using math.sqrt()
#   3. Iterating through a collection
#   4. Comparing values to find the smallest one

# Imports
import math

# charging_stations = {}
charging_stations = {
    "North":(8, 3),
    "East":(4, 7),
    "West":(-1, 2),
    "South":(-1, 2)
}

def find_nearest_station(robot_position, stations):
    """Function that loops through charging stations and finds the closest one,
    It returns (nearest names list, nearest_distance in meters)"""
    robot_x, robot_y = robot_position
    min_distance = float('inf')
    # To capture all locations of the equal minimum distance, I will use a list
    nearest_locations = []
    for pos_name, coords in stations.items():
        if not coords:
            continue
        station_x, station_y = coords
        change_in_x = station_x - robot_x
        change_in_y = station_y - robot_y
        distance = math.hypot(change_in_x, change_in_y)
        if distance < min_distance:
            min_distance = distance
            nearest_locations = [pos_name]
        elif math.isclose(distance, min_distance):
            nearest_locations.append(pos_name)
    if not nearest_locations:
        return [], None
    return nearest_locations, min_distance

robot_location = (2, 3)
station, smallest_distance = find_nearest_station(robot_location, charging_stations)
if not station:
    print("Out of luck mate :)")
else:
    print(f"Nearest Location: {', '.join(station)}: {smallest_distance:.4f}m")

# print(find_nearest_station(robot_location, charging_stations))
