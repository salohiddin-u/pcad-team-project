# statuses we use in the program
vehicle_statuses = {1: "Available", 2: "Loaded", 3: "On road"}
shipment_status = {1: "Created", 2: "In transit", 3: "Delivered"}


# ask until user write a positive number, q gives None if allowed
def ask_int(a, allow_quit=False):
    while True:
        value = input(a)
        if allow_quit and value.strip().lower() == "q":
            return None
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Please enter a positive whole number")


# get number from user and return value from the dict
def ask_choice(a, options):
    choice = ask_int(a)
    while choice not in options:
        print(f"Please choose one of: {', '.join(map(str, options))}")
        choice = ask_int(">>> ")
    return options[choice]


class Warehouse:
    def __init__(self, warehouse_id, name, capacity, current_load):
        self.warehouse_id = warehouse_id
        self.name = name
        self.capacity = capacity
        self.current_load = current_load  # how much tonne inside now

    def __str__(self):
        return f"Warehouse #{self.warehouse_id}\nName: {self.name}\nCapacity: {self.capacity} tonne\nCurrent load: {self.current_load} tonne"


class Vehicle:
    rate = 100  # price for 1 km, change in child classes
    label = "Vehicle"  # name for messages

    def __init__(self, vehicle_id, capacity, status, max_distance):
        self.vehicle_id = vehicle_id
        self.capacity = capacity
        self.status = status
        self.max_distance = max_distance

    # cost is distance x rate
    def calculate_cost(self, distance):
        return distance * self.rate

    def change_status(self, new_status):
        if new_status == self.status:
            return f"{self.label} ID: {self.vehicle_id} status is already {self.status}"
        self.status = new_status
        return f"{self.label} ID: {self.vehicle_id} status changed to {self.status}"

    def __str__(self):
        return f"{self.label} ID: {self.vehicle_id}\nCapacity: {self.capacity} tonne\nStatus: {self.status}\nMax distance: {self.max_distance} km"


class Truck(Vehicle):
    rate = 250
    label = "Truck"


class Van(Vehicle):
    rate = 150
    label = "Van"

    def __init__(self, vehicle_id, capacity, status, max_distance, refrigerated=False):
        super().__init__(vehicle_id, capacity, status, max_distance)
        self.refrigerated = refrigerated

    # if van is refrigerated it cost 20% more
    def calculate_cost(self, distance):
        cost = super().calculate_cost(distance)
        if self.refrigerated:
            cost *= 1.2
        return cost

    def __str__(self):
        return super().__str__() + f"\nRefrigerated: {'Yes' if self.refrigerated else 'No'}"


class Shipment:
    def __init__(self, shipment_id, weight, distance, from_warehouse, to_warehouse, vehicle, cost, status):
        self.shipment_id = shipment_id
        self.weight = weight
        self.distance = distance
        self.from_warehouse = from_warehouse  # where it start
        self.to_warehouse = to_warehouse  # where it must arrive
        self.vehicle = vehicle  # vehicle object or None if not loaded yet
        self.cost = cost
        self.status = status

    def change_status(self, new_status):
        if new_status == self.status:
            return f"Shipment #{self.shipment_id} status is already {self.status}"
        self.status = new_status
        return f"Shipment #{self.shipment_id} status changed to {self.status}"

    def __str__(self):
        # text is different when no vehicle
        if self.vehicle is None:
            return f"Shipment #{self.shipment_id}\nWeight: {self.weight} tonne\nDistance: {self.distance} km\nFrom: {self.from_warehouse.name}\nTo: {self.to_warehouse.name}\nVehicle: Not loaded yet\nCost: {self.cost}\nStatus: {self.status}"
        return f"Shipment #{self.shipment_id}\nWeight: {self.weight} tonne\nDistance: {self.distance} km\nFrom: {self.from_warehouse.name}\nTo: {self.to_warehouse.name}\n{self.vehicle.label} ID: {self.vehicle.vehicle_id}\nCost: {self.cost}\nStatus: {self.status}"


# number in menu -> vehicle class
vehicle_types = {1: Truck, 2: Van}

# some data to start, saved by id
vehicles = {
    1: Truck(1, 20, vehicle_statuses[3], 1200),
    2: Truck(2, 15, vehicle_statuses[2], 1000),
    3: Truck(3, 10, vehicle_statuses[1], 800),
    4: Van(4, 5, vehicle_statuses[1], 500),
    5: Van(5, 3, vehicle_statuses[1], 400),
}

warehouses = {
    1: Warehouse(1, "Tashkent", 100, 18),
    2: Warehouse(2, "Fergana", 50, 3),  # shipment 3 is delivered here
    3: Warehouse(3, "Samarkand", 80, 8),
}

shipments = {
    1: Shipment(1, 12, 200, warehouses[1], warehouses[3], vehicles[1], 50000, shipment_status[2]),
    2: Shipment(2, 8, 300, warehouses[3], warehouses[1], vehicles[2], 75000, shipment_status[1]),
    3: Shipment(3, 3, 150, warehouses[3], warehouses[2], vehicles[4], 22500, shipment_status[3]),
    4: Shipment(4, 6, 100, warehouses[1], warehouses[2], None, 0, shipment_status[1]),
}


def add_warehouse():
    warehouse_id = ask_int("Enter warehouse ID: ")
    while warehouse_id in warehouses:  # id cant be same
        print(f"Warehouse with ID {warehouse_id} already exists")
        warehouse_id = ask_int("Enter warehouse ID: ")
    name = input("Enter warehouse name: ")
    capacity = ask_int("Enter capacity (tonne): ")
    current_load = 0  # new one is empty
    warehouse = Warehouse(warehouse_id, name, capacity, current_load)
    warehouses[warehouse_id] = warehouse
    return warehouse


def show_warehouses():
    if not warehouses:
        return "No warehouses yet"
    return "\n\n".join(str(w) for w in warehouses.values())


# ask id till it found, then give back the vehicle (None if user type q)
def find_vehicle(text):
    vehicle_id = ask_int(text, True)
    while vehicle_id is not None and vehicle_id not in vehicles:
        vehicle_id = ask_int(f"Vehicle #{vehicle_id} is not found\nEnter a valid ID (q to go back): ", True)
    if vehicle_id is None:
        return None
    return vehicles[vehicle_id]


def ask_vehicle_type():
    t = "\n".join(f"{i}. {v.label}" for i, v in vehicle_types.items()) + "\n>>> "
    return ask_choice("Select type: \n" + t, vehicle_types)


def add_vehicle():
    vehicle_type = ask_vehicle_type()

    while True:  # id cant be same
        vehicle_id = ask_int("Enter Vehicle ID: ")
        if vehicle_id not in vehicles:
            break
        print(f"Vehicle ID {vehicle_id} already exists")

    capacity = ask_int("Enter the capacity of the vehicle (tonne): ")
    max_distance = ask_int("Enter max distance: ")

    # only van have refrigerated option
    if vehicle_type is Van:
        is_refrigerated = input("Is Van refrigerated? (Y/N) ").strip().upper()
        while is_refrigerated not in ("Y", "N"):  # ask again till y or n
            print("Please enter Y or N")
            is_refrigerated = input("Is Van refrigerated? (Y/N) ").strip().upper()
        refrigerated = is_refrigerated == "Y"
        vehicle = vehicle_type(vehicle_id, capacity, vehicle_statuses[1], max_distance, refrigerated)
    else:
        vehicle = vehicle_type(vehicle_id, capacity, vehicle_statuses[1], max_distance)
    vehicles[vehicle_id] = vehicle
    return vehicle


def calculate_cost():
    vehicle = find_vehicle("Enter vehicle ID: ")
    if vehicle is None:
        return "Back to the menu"
    distance = ask_int("Enter distance: ")
    while distance > vehicle.max_distance:  # cant go more than max distance
        print(f"Distance must not exceed {vehicle.max_distance} km")
        distance = ask_int("Enter distance: ")
    cost = vehicle.calculate_cost(distance)
    return cost


def show_vehicles():
    if not vehicles:
        return "No vehicles yet"
    return "\n\n".join(str(v) for v in vehicles.values())


# ask id till it found, then give back the warehouse (None if user type q)
def find_warehouse(text):
    warehouse_id = ask_int(text, True)
    while warehouse_id is not None and warehouse_id not in warehouses:
        warehouse_id = ask_int(f"Warehouse #{warehouse_id} is not found\nEnter a valid ID (q to go back): ", True)
    if warehouse_id is None:
        return None
    return warehouses[warehouse_id]


# ask id till it found, then give back the shipment (None if user type q)
def find_shipment(text):
    shipment_id = ask_int(text, True)
    while shipment_id is not None and shipment_id not in shipments:
        shipment_id = ask_int(f"Shipment #{shipment_id} is not found\nEnter a valid ID (q to go back): ", True)
    if shipment_id is None:
        return None
    return shipments[shipment_id]


def add_shipment():
    # need 2 warehouses at least, one for from and one for to
    if len(warehouses) < 2:
        return "You need at least 2 warehouses to add a shipment"
    shipment_id = ask_int("Enter shipment ID: ")
    while shipment_id in shipments:  # id cant be same
        print(f"Shipment with ID {shipment_id} already exists")
        shipment_id = ask_int("Enter shipment ID: ")

    # ask again if from warehouse have not enough free space
    while True:
        from_warehouse = find_warehouse("Enter source warehouse ID: ")
        if from_warehouse is None:
            return "Back to the menu"
        weight = ask_int("Enter weight (tonne): ")
        free_space = from_warehouse.capacity - from_warehouse.current_load
        if weight <= free_space:
            break
        print(f"Warehouse {from_warehouse.name} does not have enough space ({free_space} tonne left)")

    # destination cant be same as source
    while True:
        to_warehouse = find_warehouse("Enter destination warehouse ID: ")
        if to_warehouse is None:
            return "Back to the menu"
        if to_warehouse.warehouse_id != from_warehouse.warehouse_id:
            break
        print("Destination must be different from the source warehouse")

    distance = ask_int("Enter distance: ")

    # new shipment have no vehicle and no cost, status is created
    shipment = Shipment(shipment_id, weight, distance, from_warehouse, to_warehouse, None, 0, shipment_status[1])
    shipments[shipment_id] = shipment
    from_warehouse.current_load += weight  # source warehouse now keep this shipment
    return shipment


def load_shipment():
    shipment = find_shipment("Enter shipment ID: ")
    if shipment is None:
        return "Back to the menu"
    # delivered check is first, so it not say "already loaded"
    if shipment.status == shipment_status[3]:
        return f"Shipment #{shipment.shipment_id} is already delivered and cannot be loaded"
    if shipment.vehicle is not None:
        return f"Shipment #{shipment.shipment_id} is already loaded into {shipment.vehicle.label} #{shipment.vehicle.vehicle_id}"

    vehicle = find_vehicle("Enter vehicle ID: ")
    if vehicle is None:
        return "Back to the menu"

    # vehicle must be free and can carry the shipment
    if vehicle.status != vehicle_statuses[1]:
        return f"{vehicle.label} #{vehicle.vehicle_id} is not available (status: {vehicle.status})"
    if shipment.weight > vehicle.capacity:
        return f"Weight {shipment.weight} tonne exceeds the vehicle's capacity ({vehicle.capacity} tonne)"
    if shipment.distance > vehicle.max_distance:
        return f"Distance {shipment.distance} km exceeds the vehicle's max distance ({vehicle.max_distance} km)"

    shipment.vehicle = vehicle
    shipment.cost = vehicle.calculate_cost(shipment.distance)  # cost count when load
    vehicle.change_status(vehicle_statuses[2])  # vehicle become loaded
    return shipment


def change_shipment_status():
    shipment = find_shipment("Enter shipment ID: ")
    if shipment is None:
        return "Back to the menu"
    print(f"Current status of shipment #{shipment.shipment_id}: {shipment.status}")
    if shipment.vehicle is None:
        return "Shipment is not loaded into a vehicle yet. Load it first"
    if shipment.status == shipment_status[3]:
        return "Delivered shipment cannot be changed"
    new_status = ask_choice("Select status of shipment:\n1. Created\n2. In transit\n3. Delivered\n>>> ", shipment_status)
    if new_status == shipment.status:
        return shipment.change_status(new_status)

    # delivered only if destination warehouse have enough space
    if new_status == shipment_status[3]:
        free_space = shipment.to_warehouse.capacity - shipment.to_warehouse.current_load
        if shipment.weight > free_space:
            return f"Cannot deliver, warehouse {shipment.to_warehouse.name} does not have enough space ({free_space} tonne left)"

    result = shipment.change_status(new_status)

    # vehicle and warehouse should change too
    if new_status == shipment_status[1]:
        shipment.vehicle.change_status(vehicle_statuses[2])  # created -> loaded
    elif new_status == shipment_status[2]:
        shipment.vehicle.change_status(vehicle_statuses[3])  # in transit -> on road
    elif new_status == shipment_status[3]:
        shipment.vehicle.change_status(vehicle_statuses[1])  # delivered -> available again
        shipment.from_warehouse.current_load -= shipment.weight  # goods leave the source
        shipment.to_warehouse.current_load += shipment.weight  # and come to destination
    return result


def show_shipments():
    if not shipments:
        return "No shipments yet"
    return "\n\n".join(str(s) for s in shipments.values())


main_menu = """\nLogistics Management
1. Shipments
2. Vehicles
3. Warehouses
4. Exit
>>> """

shipment_menu = """\nShipments
1. Add shipment
2. Load shipment
3. Change shipment status
4. All shipments
5. Back
>>> """

vehicle_menu = """\nVehicles
1. Show all vehicles
2. Add vehicle
3. Calculate cost
4. Back
>>> """

warehouse_menu = """\nWarehouses
1. Show all warehouses
2. Add warehouse
3. Back
>>> """


# submenus repeat until user choose back
def shipments_menu():
    while True:
        choice = ask_int(shipment_menu)
        if choice == 1:
            print(add_shipment())
        elif choice == 2:
            print(load_shipment())
        elif choice == 3:
            print(change_shipment_status())
        elif choice == 4:
            print(show_shipments())
        elif choice == 5:
            break  # return to main menu
        else:
            print("Invalid choice. Choose from 1 to 5")


def vehicles_menu():
    while True:
        choice = ask_int(vehicle_menu)
        if choice == 1:
            print(show_vehicles())
        elif choice == 2:
            print(add_vehicle())
        elif choice == 3:
            print(calculate_cost())
        elif choice == 4:
            break
        else:
            print("Invalid choice. Choose from 1 to 4")


def warehouses_menu():
    while True:
        choice = ask_int(warehouse_menu)
        if choice == 1:
            print(show_warehouses())
        elif choice == 2:
            print(add_warehouse())
        elif choice == 3:
            break
        else:
            print("Invalid choice. Choose from 1 to 3")


# program start here, main menu loop
while True:
    choice = ask_int(main_menu)

    if choice == 1:
        shipments_menu()
    elif choice == 2:
        vehicles_menu()
    elif choice == 3:
        warehouses_menu()
    elif choice == 4:
        print("Exiting the program")
        break  # stop the program
    else:
        print("Invalid choice. Choose from 1 to 4")