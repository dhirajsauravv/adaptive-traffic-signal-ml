from controller import traffic_controller
from traffic import generate_traffic, update_traffic

traffic = generate_traffic()

for i in range(0,10):
    
    print('Cycle', i + 1)
    print('Before: ', traffic)
    print('Decision: ', traffic_controller(traffic))
    (direction, green_time) = traffic_controller(traffic)
    traffic = update_traffic(traffic, direction, green_time)
    print('After: ', traffic)
    print('\n')

