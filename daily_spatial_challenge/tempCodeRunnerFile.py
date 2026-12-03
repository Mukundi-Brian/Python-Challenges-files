# Testing code :)

# warehouse_data
warehouse = [
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 1],
    [1, 0, 0, 1, 0],
    [0, 0, 0, 0, 0]
]
# print(len(warehouse))
# print(len(warehouse[0]))

direction = {"up":(-1, 0),
             "down":(1, 0),
             "left":(0, -1),
             "right":(0, 1)
            }

robot_position = (1, 1)

# miam_names = []

# miam_names.append("Miam")
# miam_names.append("Muhahahaha, you are a genius")

# print(miam_names)
# for pos_name, (d_row, d_col) in direction.items():
#     new_row = robot_position[0] + d_row
#     new_col = robot_position[1] + d_col
#     if new_row < 0 or new_row >= len(warehouse):
#         print("Out of bounds")
#         continue
#     elif new_col < 0 or new_col >= len(warehouse[0]):
#         print("Out of bounds")
#         continue
#     new_robot_pos = warehouse[new_row][new_col]
#     if new_robot_pos == 0:
#         print(f"{pos_name}: safe")
#     elif new_robot_pos == 1:
#         print(f"{pos_name}: unsafe")
#     else:
#         print("Something is wrong but I can't tell you what :)")

# smallest = float('inf')

# for i in range(5):
#     val = int(input("Enter a number: "))
#     if val < smallest:
#         smallest = val
# print(smallest)
# number_1 = (30, 12)
# number_2 = (42, 10)
# ranged_no = 0

# my_num = 1/10 * 100
# print(my_num)

# miam_score = [100, 11, 0, 80, 70]
# avg_miam_score = sum(miam_score) / len(miam_score)
# # print(min(miam_score))
# print(avg_miam_score)

# def testing_values(num):
#     if num > 0.1:
#         print("Rough")
#     print("Smooth")

# testing_values(0)

# import time

# for i in range(3, 0, -1):
#     print(i, end="\r")
#     time.sleep(2)
# print("Happy new YEAR!!! Miam")

scores = [100, 80, 65, 55, 80]

largest_num = 0
smallest_num = float('inf')
for num in scores:
    if num > largest_num:
        largest_num = num
    elif num < smallest_num:
        smallest_num = num
print(largest_num)
print(smallest_num)
