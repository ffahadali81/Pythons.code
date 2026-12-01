class Customer:
    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.measurements = {}

    def add_measurements(self):
        print("\n--- Customer Measurements ---")
        self.measurements["Chest"] = float(input("Chest: "))
        self.measurements["Waist"] = float(input("Waist: "))
        self.measurements["Shoulder"] = float(input("Shoulder: "))
        self.measurements["Sleeve"] = float(input("Sleeve: "))
        self.measurements["Shirt Length"] = float(input("Shirt Length: "))
        self.measurements["Neck"] = float(input("Neck: "))
        self.measurements["Trouser Length"] = float(input("Trouser Length: "))
        self.measurements["Hip"] = float(input("Hip: "))
        print("Measurements saved successfully!")

    def show_details(self):
        print("\n--- Customer Details ---")
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("\nMeasurements:")
        if self.measurements:
            for key, value in self.measurements.items():
                print(key, ":", value)
        else:
            print("No measurements available.")


class StitchingOrder:
    def __init__(self, order_id, customer, dress_type, quantity, price):
        self.order_id = order_id
        self.customer = customer
        self.dress_type = dress_type
        self.quantity = quantity
        self.price = price
        self.total = quantity * price
        self.status = "Pending"

    def show_order(self):
        print("\n--- Stitching Order ---")
        print("Order ID:", self.order_id)
        print("Customer:", self.customer.name)
        print("Dress Type:", self.dress_type)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Total Bill:", self.total)
        print("Status:", self.status)

class TailorShop:
    def __init__(self):
        self.customers = []
        self.orders = []
        self.customer_id = 1
        self.order_id = 1
    def add_customer(self):
        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        customer = Customer(self.customer_id, name, phone)
        self.customers.append(customer)
        self.customer_id += 1
        print("Customer Added Successfully!")
        customer.add_measurements()

    def view_customers(self):
        if not self.customers:
            print("No customers found.")
            return
        for customer in self.customers:
            customer.show_details()

    def search_customer(self):
        search_id = int(input("Enter Customer ID: "))
        for customer in self.customers:
            if customer.customer_id == search_id:
                customer.show_details()
                return customer
        print("Customer Not Found!")
        return None

    def update_measurements(self):
        customer = self.search_customer()
        if customer:
            customer.add_measurements()

    def create_order(self):
        customer = self.search_customer()
        if customer is None:
            return
        if not customer.measurements:
            print("Please add customer measurements first.")
            return
        dress_type = input("Enter Dress Type: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price Per Dress: "))
        order = StitchingOrder(
            self.order_id,
            customer,
            dress_type,
            quantity,
            price
        )
        self.orders.append(order)
        self.order_id += 1
        print("Order Created Successfully!")
        order.show_order()

    def view_orders(self):
        if not self.orders:
            print("No orders available.")
            return
        for order in self.orders:
            order.show_order()

    def update_order_status(self):
        order_id = int(input("Enter Order ID: "))
        for order in self.orders:
            if order.order_id == order_id:
                print("1. Pending")
                print("2. In Progress")
                print("3. Completed")
                choice = input("Select Status: ")
                if choice == "1":
                    order.status = "Pending"
                elif choice == "2":
                    order.status = "In Progress"
                elif choice == "3":
                    order.status = "Completed"
                else:
                    print("Invalid Choice!")
                    return
                print("Order Status Updated!")
                return
        print("Order Not Found!")


def main():

    shop = TailorShop()

    while True:

        print("\n================================")
        print("     TAILOR SHOP SYSTEM")
        print("================================")

        print("1. Add New Customer")
        print("2. View All Customers")
        print("3. Search Customer")
        print("4. Update Measurements")
        print("5. Create Stitching Order")
        print("6. View All Orders")
        print("7. Update Order Status")
        print("8. Exit")
        choice = input("\nEnter Your Choice: ")
        if choice == "1":
            shop.add_customer()
        elif choice == "2":
            shop.view_customers()
        elif choice == "3":
            shop.search_customer()
        elif choice == "4":
            shop.update_measurements()
        elif choice == "5":
            shop.create_order()
        elif choice == "6":
            shop.view_orders()
        elif choice == "7":
            shop.update_order_status()
        elif choice == "8":
            print("Thank You for Using Tailor Shop System!")
            break
        else:
            print("Invalid Choice! Try Again.")
main()