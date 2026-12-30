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

print(traci.route.getIDList())

time = 0

for i in range(10):

    for direction in traci.route.getIDList():
        traci.vehicle.add(f"car_{direction}_{i+1}", direction, depart= time)
    time += 2
    


for i in range(120):
    traci.simulationStep()
    
    print(f'Time: {traci.simulation.getTime()}')
    print(f'Phase: {traci.trafficlight.getPhase("J")}')
    print(f'State: {traci.trafficlight.getRedYellowGreenState("J")}')
    print(f'Duration: {traci.trafficlight.getPhaseDuration("J")}')
    print(f'Remaining: { traci.trafficlight.getNextSwitch("J") - traci.simulation.getTime()}')

traci.close()