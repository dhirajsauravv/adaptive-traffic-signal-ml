import traci

traci.start([
    "sumo-gui",
    "-n",
    "simulation/network/traffic.net.xml",
    "--start",
    "--delay", "100"
])

print("SUMO connected successfully")

# print("Edges:", traci.edge.getIDList())

# print("Lanes:", traci.lane.getIDList())

# print("Traffic lights:", traci.trafficlight.getIDList())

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
    print(
    traci.simulation.getTime(),
    traci.vehicle.getIDCount()
)




# traci.vehicle.add("car_1", "north", depart="0")
# traci.vehicle.add("car_2", "north", depart="5")

# # incoming_edges = []
# # for edge in traci.edge.getIDList():
# #     if edge.endswith('in'):
# #         incoming_edges.append(edge)

# # print(incoming_edges)

# for i in range(60):
#     traci.simulationStep()
    

#     for vehicle_id in traci.vehicle.getIDList():
#         print('Time: ', traci.simulation.getTime())
#         print('Vehicle: ', vehicle_id)
#         print('Road: ', traci.vehicle.getRoadID(vehicle_id))
#         print('Lane: ', traci.vehicle.getLaneID(vehicle_id))
#         print('Speed: ', traci.vehicle.getSpeed(vehicle_id))
#         print('Waiting Time: ', traci.vehicle.getWaitingTime(vehicle_id))

traci.close()