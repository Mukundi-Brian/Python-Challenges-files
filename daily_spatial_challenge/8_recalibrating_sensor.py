# An autonomous robot uses a distance sensor to measure how far away an obstacle is.However, sensor measurements are rarely perfectly consistent. Even when the robot is stationary, the sensor might report inconsistent values.

# sensor filtering - a moving average is one simple filter; more advanced systems may use median filters or kalman filters

sensor_readings = [2.0, 2.2, 2.1, 2.3, 2.2]

def moving_average(readings):
    """Returns a list of averages of the readings if readings has more than 3 values"""
    if len(readings) < 3:
        return []
    averages = []
    for i in range(1, len(readings) -1):
        avg_3 = (readings[i - 1] + readings[i] + readings[i + 1]) / 3
        averages.append(avg_3)
    return averages

print(moving_average(sensor_readings))
