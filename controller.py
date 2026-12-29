from analysis import most_congested

def calculate_green_light(vehicle_count):
    green_light_time = 0

    if vehicle_count < 10:
        green_light_time = 15
    elif 10 <= vehicle_count <= 29:
        green_light_time = 30
    else:
        green_light_time = 45

    return green_light_time

def traffic_controller(traffic):

    if traffic == {} or most_congested(traffic) == None:
        direction = None
        green_light_time = 0
    else:
        direction = most_congested(traffic)
        green_light_time = calculate_green_light(traffic[direction])

    return (direction, green_light_time)