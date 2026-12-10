# Logistics Management System

A console program for a logistics company. It manages shipments, vehicles
and warehouses, and calculates the delivery cost.

Team project for the PCAD course. Language: Python.

## Team

| Name | Part of the project |
|------|---------------------|
| Salohiddin Usmonaliyev| Vehicle classes (Vehicle, Truck, Van) |
| Muxammad Asilov| Shipment class and cost calculation |
| Muxammad Maxmudov| Warehouse class and main menu |

## How to run

1. Download the file `main.py`.
2. Run in the terminal: `python main.py`

## Menu

The program has a main menu and three submenus. Every submenu has a
"Back" option that returns to the main menu.

```
Logistics Management
1. Shipments
2. Vehicles
3. Warehouses
4. Exit
```

**Shipments**

```
1. Add shipment
2. Load shipment
3. Change shipment status
4. All shipments
5. Back
```

**Vehicles**

```
1. Show all vehicles
2. Add vehicle
3. Calculate cost
4. Back
```

**Warehouses**

```
1. Show all warehouses
2. Add warehouse
3. Back
```

## Classes

- **Warehouse**: id, name, capacity, current load.
- **Vehicle** (parent class): id, capacity, status, max distance.
  - **Truck** (child): 250 per km.
  - **Van** (child): 150 per km, +20% if the van is refrigerated.
- **Shipment**: id, weight, distance, warehouse, vehicle, cost, status.

## Rules of the program

- Vehicle statuses: Available, Loaded, On road.
- Shipment statuses: Created, In transit, Delivered.
- All IDs (vehicle, shipment, warehouse) must be unique.
- A warehouse must have enough free space for a new shipment, and its
  current load grows when a shipment is added.
- A shipment can be loaded only into an available vehicle.
  The weight must not exceed the vehicle capacity, and the distance must
  not exceed the vehicle max distance.
- The cost of a shipment is calculated when it is loaded into a vehicle.
- A shipment must be loaded before its status can be changed.
- The vehicle status follows the shipment status:
  Created -> Loaded, In transit -> On road, Delivered -> Available.
- When a shipment is delivered, its weight is removed from the warehouse load.
- A delivered shipment cannot be loaded again or changed.
- When adding a refrigerated van, the answer is Y or N (small letters are
  also fine). Other answers are asked again.
- Cost = distance * rate of the vehicle.

## Concepts used

| Concept | Where in the code |
|---------|-------------------|
| Variables, input, print | `input()`, `print()` in all functions |
| Conditions and loops | `if/elif/else`, `while True` in the menus and in `ask_int` |
| Dictionaries | `vehicles`, `warehouses`, `shipments`, `vehicle_statuses` |
| Functions with parameters and return | `ask_int`, `find_vehicle`, `add_shipment` |
| Menus with submenus | `shipments_menu`, `vehicles_menu`, `warehouses_menu` |
| Input check | `ask_int`, `ask_choice`, Y/N check in `add_vehicle` |
| Classes, constructors, `self`, `__str__` | `Warehouse`, `Vehicle`, `Shipment` |
| Inheritance, `super()`, overriding | `Truck`, `Van` extend `Vehicle` |

## Example

Calculate the cost for Truck 1 and a distance of 200 km:

```
Logistics Management
1. Shipments
2. Vehicles
3. Warehouses
4. Exit
>>> 2

Vehicles
1. Show all vehicles
2. Add vehicle
3. Calculate cost
4. Back
>>> 3
Enter vehicle ID: 1
Enter distance: 200
50000
```
