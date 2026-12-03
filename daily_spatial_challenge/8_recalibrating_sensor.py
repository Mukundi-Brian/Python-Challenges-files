# An autonomous robot uses a distance sensor to measure how far away an obstacle is.However, sensor measurements are rarely perfectly consistent. Even when the robot is stationary, the sensor might report inconsistent values.

# sensor filtering - a moving average is one simple filter; more advanced systems may use median filters or kalman filters

sensor_readings = [2.0, 2.2, 2.1, 2.3, 2.2]

def moving_average(readings):
    """Returns an average of the moving averages of the readings"""
    averages = []
    for num in len(readings):
        if len(readings) <= 3:
            sum_avg = num + num
