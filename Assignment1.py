#Name: Omar Mohamed Mostafa
#ID: 25020222
# Classes
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number
    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0.0
        self.__delivery_fee = 0.0
        self.Destination = destination
        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
    def get_tracking_code(self):
        return self.__tracking_code
    def get_description(self):
        return self.__description
    def set_description(self, description):
        if description.strip() != "":
            self.__description = description.strip()
        else:
            print("Invalid description")
    def get_weight(self):
        return self.__weight
    def set_weight(self, weight):
        if weight > 0:
            self.__weight = weight
        else:
            print("Invalid weight")
    def get_delivery_fee(self):
        return self.__delivery_fee
    def __set_delivery_fee(self, delivery_fee):
        if delivery_fee > 0:
            self.__delivery_fee = delivery_fee
        else:
            print("Invalid delivery fee")
    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)
    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__set_delivery_fee(newFee)
    def PrintShipment(self):
        print("Tracking Code:", self.__tracking_code)
        print("Description:", self.__description)
        print("Weight:", self.__weight)
        print("Delivery Fee:", self.__delivery_fee)
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.get_estimated_cost())
class DeliveryCenter:
    def __init__(self):
        self.__shipments = []
        for i in range(10):
            self.__shipments.append(None)
    def indexer(self, index, shipment=None):
        if index < 0 or index >= len(self.__shipments):
            if shipment == None:
                return None
            else:
                return
        if shipment == None:
            return self.__shipments[index]
        else:
            self.__shipments[index] = shipment
    def AddShipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] == None:
                self.__shipments[i] = shipment
                return True
        return False
# main
def main():
    center = DeliveryCenter()
    print("Enter Data for 3 Shipments:")
    for i in range(3):
        print(f"\nShipment {i + 1}:")
        tracking_code = input("Enter Tracking Code: ").strip()
        description = input("Enter Description: ").strip()
        while description == "":
            print("Description cannot be empty.")
            description = input("Enter Description: ").strip()
        weight = float(input("Enter Weight: "))
        while weight <= 0:
            print("Weight must be greater than 0.")
            weight = float(input("Enter Weight: "))
        delivery_fee = float(input("Enter Delivery Fee: "))
        while delivery_fee <= 0:
            print("Delivery fee must be greater than 0.")
            delivery_fee = float(input("Enter Delivery Fee: "))
        city = input("Enter City: ").strip()
        street = input("Enter Street: ").strip()
        building_number = int(input("Enter Building Number: "))
        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)
        added = center.AddShipment(shipment)
        if added:
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")
    print("\nAll Shipments")
    for i in range(3):
        s = center.indexer(i)
        if s != None:
            s.PrintShipment()
    search_code = input("\nEnter tracking code to search: ").strip()
    found = False
    for i in range(10):
        s = center.indexer(i)
        if s != None:
            if s.get_tracking_code() == search_code:
                print("\nShipment Found:")
                s.PrintShipment()
                found = True
                break
    if not found:
        print("Shipment not found.")
    print("\nAddress Copy Test:")
    addr1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    addr2 = DeliveryAddress(addr1.City, addr1.Street, addr1.BuildingNumber)
    addr2.City = "Alexandria"
    addr2.Street = "Corniche Road"
    addr2.BuildingNumber = 42
    print("Original Address:", addr1.GetFullAddress())
    print("Copied Address:", addr2.GetFullAddress())
main()