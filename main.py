import sys
from di_container import DIContainer
from models.customer import Customer
from strategies.strategy_standard import StandardPricingStrategy
from strategies.strategy_express import ExpressPricingStrategy
from factories.factory_vehicle import VehicleFactory
import ui_utils

# Init
container = DIContainer()
manager = container.get_transport_manager()

# Pre-load data
manager.add_vehicle(VehicleFactory.create_vehicle("truck", "AA1111", 5000))
manager.add_vehicle(VehicleFactory.create_vehicle("van", "BB2222", 1000))

def create_order_menu():
    ui_utils.print_header("NEW ORDER")
    name = ui_utils.get_input("Your Name")
    email = ui_utils.get_input("Your Email")
    customer = Customer(name, "000-000", email)
    
    origin = ui_utils.get_input("Origin City")
    dest = ui_utils.get_input("Destination City")
    try:
        weight = float(ui_utils.get_input("Cargo Weight (kg)"))
    except ValueError:
        print("Invalid weight!")
        return

    print("\nSelect Service Level:")
    print("1. Standard Economy")
    print("2. Express VIP")
    choice = ui_utils.get_input("Choice")
    
    strategy = StandardPricingStrategy()
    if choice == "2":
        strategy = ExpressPricingStrategy()
        
    try:
        order = manager.create_order(customer, origin, dest, weight, strategy)
        print(f"\nSUCCESS! Order created. ID: {order.id}")
        
        if ui_utils.get_input("Execute delivery now? (y/n)").lower() == 'y':
            manager.process_order(order.id)
    except ValueError as e:
        print(f"Error: {e}")

def main_loop():
    while True:
        ui_utils.clear_screen()
        ui_utils.print_header("TRANSPORT COMPANY (STRUCTURED)")
        print("1. Create New Order")
        print("2. View All Orders")
        print("3. Exit")
        
        cmd = ui_utils.get_input("Select")
        
        if cmd == "1":
            create_order_menu()
            ui_utils.pause()
        elif cmd == "2":
            manager.list_orders()
            ui_utils.pause()
        elif cmd == "3":
            sys.exit()

if __name__ == "__main__":
    main_loop()