import traci

traci.start([
    "sumo-gui",
    "-n",
    "simulation/network/traffic.net.xml",
    "--start",
    "--delay", "100"
])

print("SUMO connected successfully")

def get_traffic_state():
    traffic = {}

    for edge in traci.edge.getIDList():
        if edge.endswith('in'):
            traffic[edge]={     
            "vehicle_count" : traci.edge.getLastStepVehicleNumber(edge),
            "queue_length" : traci.edge.getLastStepHaltingNumber(edge),
            "mean_speed" : traci.edge.getLastStepMeanSpeed(edge),
            "waiting_time" : traci.edge.getWaitingTime(edge),
            }

    return traffic


traci.route.add("north", ["Nin", "Sout"])
traci.route.add("south", ["Sin", "Nout"])
traci.route.add("east", ["Ein", "Wout"])
traci.route.add("west", ["Win", "Eout"])


time = 0

for i in range(10):

    for direction in traci.route.getIDList():
        traci.vehicle.add(f"car_{direction}_{i+1}", direction, depart= time)
    time += 2
    
traffic_junction = traci.trafficlight.getIDList()[0]

def get_signal_mapping(junction):
    for index, signal in enumerate(traci.trafficlight.getControlledLinks(junction)):
        print(f'Link {index}: {signal}')

get_signal_mapping(traffic_junction)

# for i in range(120):
#     traci.simulationStep()

#     time = traci.simulation.getTime()
#     phase = traci.trafficlight.getPhase(traffic_junction)
#     state = traci.trafficlight.getRedYellowGreenState(traffic_junction)
#     duration = traci.trafficlight.getPhaseDuration(traffic_junction)
#     remaining_time = traci.trafficlight.getNextSwitch(traffic_junction) - traci.simulation.getTime()

#     print(f'Time: {time}')
#     print(f'Phase: {phase}')
#     print(f'State: {state}')
#     print(f'Duration: {duration}')
#     print(f'Remaining: {remaining_time}')

traci.close()