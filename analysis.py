def most_congested(traffic):
    
    max_length_direction = None
    max_length = 0

    for direction in traffic:
        if traffic[direction] > max_length:
            max_length_direction = direction
            max_length = traffic[direction]

    return max_length_direction