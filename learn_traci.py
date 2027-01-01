import traci

def create_routes(): 
    traci.route.add("north", ["Nin", "Sout"])
    traci.route.add("south", ["Sin", "Nout"])
    traci.route.add("east", ["Ein", "Wout"])
    traci.route.add("west", ["Win", "Eout"])

def generate_vehicles():
    routes = traci.route.getIDList()

    for i in range(10):

        for direction in routes:
            traci.vehicle.add(f"car_{direction}_{i+1}", direction, depart= i * 2)
        

def get_traffic_state():
    traffic = {}

    for edge in traci.edge.getIDList():
        if edge.endswith('in'):
            traffic[edge]={     
                "vehicle_count": traci.edge.getLastStepVehicleNumber(edge),
                "queue_length": traci.edge.getLastStepHaltingNumber(edge),
                "mean_speed": traci.edge.getLastStepMeanSpeed(edge),
                "waiting_time": traci.edge.getWaitingTime(edge),
            }

    return traffic

def get_signal_mapping(junction):
    for index, signal in enumerate(traci.trafficlight.getControlledLinks(junction)):
        print(f'Link {index}: {signal}')

def run_simulation(junction):
    for _ in range(120):
        traci.simulationStep()
        time = traci.simulation.getTime()
        phase = traci.trafficlight.getPhase(junction)
        if time == 5 and phase == 0:
            traci.trafficlight.setPhaseDuration(junction, 10)
        
        remaining_time = traci.trafficlight.getNextSwitch(junction) - time

        print("Time: ", time)
        print("Phase: ", phase)
        print("Remaining Time: ", remaining_time)




def main():
    traci.start([
        "sumo-gui",
        "-n",
        "simulation/network/traffic.net.xml",
        "--start",
        "--delay", "100"
    ])

    try:
        print("SUMO connected successfully")

        create_routes()
        generate_vehicles()

        traffic_junction = traci.trafficlight.getIDList()[0]

        run_simulation(traffic_junction)

        get_signal_mapping(traffic_junction)

    finally:
        traci.close()

if __name__ == "__main__":
    main()