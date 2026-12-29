import random

def generate_traffic():

    traffic = {'North': random.randint(0,50),
               'East': random.randint(0,50),
               'South': random.randint(0,50),
               'West': random.randint(0,50)}

    return traffic

def update_traffic(traffic, direction, green_time):

    if direction is not None:
        
        vehicle_depart = green_time // 2
        traffic[direction] -= vehicle_depart

        if traffic[direction] < 0:
            traffic[direction] = 0

    for direc in traffic:
        traffic[direc] += random.randint(0,10)

    return traffic

