# An autonomous vehicle's camera detects a pedestrian. Its software identifies a rectangular area around the pedestrian, but it needs to calculate the pedestrian's centre to estimate their position in the image.

# Image coordinates usually start at the top left corner. X increases toward the right, while y increases downwards

# Center is calculated as:
#   x_c = (x_min + x_max) / 2
#   y_c = (y_min + y_max) / 2

# A bounding box is a rectangular region defined by coordinate boundaries that represent an area of interest in an image :)

# pedestrian = (120, 80, 220, 280)
# The order is: x_min, y_min, x_max, y_max

# The function should return:
#   1. center of coordinates (x, y)
#   2. The width of the box
#   3. The height of the box

def analyse_box(box, image_width:int = 640, image_height:int = 480):
    """Function that returns the coordinates for the center of a bounding box as well as the width and height of the bounding box as well as the normalized x and y"""
    x_min, y_min, x_max, y_max = box

    # Center of the box:
    x_center = (x_min + x_max) / 2
    y_center = (y_min + y_max) / 2

    # Width of the box
    bounding_box_width = x_max - x_min

    # Height of the box
    bounding_box_height = y_max - y_min

    # Normalized center
    normalized_x = x_center / image_width
    normalized_y = y_center / image_height

    return (x_center, y_center), (bounding_box_width, bounding_box_height), (normalized_x, normalized_y)

pedestrian = (120, 80, 220, 280)

box_c, box_size, box_norm = analyse_box(pedestrian)

x_c, y_c = box_c
box_w, box_h = box_size
norm_x, norm_y = box_norm

print(f"""
Center_X: {x_c}
Center_Y: {y_c}
Normalized_X: {norm_x:.2f}
Normalized_Y: {norm_y:.2f}
Width: {box_w}
Height: {box_h}
""")
