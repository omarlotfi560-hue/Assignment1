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
        self.__weight = 0
        self.__delivery_fee = 0
        self.Destination = destination
        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
    def get_tracking_code(self):
        return self.__tracking_code
    def get_description(self):
        return self.__description
    def set_description(self, description):
        if description != None and description.strip() != "":
            self.__description = description.strip()
        else:
            print("Invalid description")
    def get_weight(self):
        return self.__weight
    def set_weight(self, weight):
        if weight > 0:
            if weight == int(weight):
                weight = int(weight)
            self.__weight = weight
        else:
            print("Invalid weight")
    def get_delivery_fee(self):
        return self.__delivery_fee
    def __set_delivery_fee(self, delivery_fee):
        if delivery_fee > 0:
            if delivery_fee == int(delivery_fee):
                delivery_fee = int(delivery_fee)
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
        print("Weight:", self.__weight, "KG")
        print("Delivery Fee:", self.__delivery_fee, "EGP")
        if self.Destination != None:
            print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
    def PrintShipment(self):
        print("Standard Shipment")
        super().PrintShipment()
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__extra_fee = 0
        self.set_extra_fee(extra_fee)
    def get_extra_fee(self):
        return self.__extra_fee
    def set_extra_fee(self, extra_fee):
        if extra_fee >= 0:
            if extra_fee == int(extra_fee):
                extra_fee = int(extra_fee)
            self.__extra_fee = extra_fee
        else:
            print("Invalid extra fee")
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.__extra_fee
    def PrintShipment(self):
        print("Express Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        if self.Destination != None:
            print("Destination:", self.Destination.GetFullAddress())
        print("Extra Fee:", self.__extra_fee, "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__destination_country = ""
        self.__customs_fee = 0
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)
    def get_destination_country(self):
        return self.__destination_country
    def set_destination_country(self, destination_country):
        if destination_country != None and destination_country.strip() != "":
            self.__destination_country = destination_country.strip()
        else:
            print("Invalid destination country")
    def get_customs_fee(self):
        return self.__customs_fee
    def set_customs_fee(self, customs_fee):
        if customs_fee >= 0:
            if customs_fee == int(customs_fee):
                customs_fee = int(customs_fee)
            self.__customs_fee = customs_fee
        else:
            print("Invalid customs fee")
    def get_estimated_cost(self):
        return super().get_estimated_cost() + self.__customs_fee
    def PrintShipment(self):
        print("International Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        if self.Destination != None:
            print("Destination:", self.Destination.GetFullAddress())
        print("Destination Country:", self.__destination_country)
        print("Customs Fee:", self.__customs_fee, "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class DeliveryCenter:
    def __init__(self, center_name=""):
        self.CenterName = center_name
        self.__shipments = []
        for i in range(20):
            self.__shipments.append(None)
    def indexer(self, index, shipment=None):
        if index < 0 or index >= len(self.__shipments):
            if shipment == None:
                return None
            return
        if shipment == None:
            return self.__shipments[index]
        self.__shipments[index] = shipment
    def AddShipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] == None:
                self.__shipments[i] = shipment
                return True
        return False
    def RemoveShipment(self, tracking_code):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] != None and self.__shipments[i].get_tracking_code() == tracking_code:
                self.__shipments[i] = None
                return True
        return False
    def PrintAllShipments(self):
        print("Delivery Center", self.CenterName)
        for i in range(len(self.__shipments)):
            if self.__shipments[i] != None:
                self.__shipments[i].PrintShipment()
def main():
    center_name = input("Enter Delivery Center Name:\n")
    center = DeliveryCenter(center_name.strip())
    items = []
    for i in range(3):
        tc = input("Enter Tracking Code: ")
        desc = input("Enter Description: ")
        while desc.strip() == "":
            desc = input("Enter Description: ")
        w = float(input("Enter Weight: "))
        while w <= 0:
            w = float(input("Enter Weight: "))
        fee = float(input("Enter Delivery Fee: "))
        while fee <= 0:
            fee = float(input("Enter Delivery Fee: "))
        city = input("Enter City: ")
        while city.strip() == "":
            city = input("Enter City: ")
        street = input("Enter Street: ")
        while street.strip() == "":
            street = input("Enter Street: ")
        b_num = int(input("Enter Building Number: "))
        addr = DeliveryAddress(city.strip(), street.strip(), b_num)
        if i == 0:
            items.append(StandardShipment(tc.strip(), desc, w, fee, addr))
        elif i == 1:
            extra = float(input("Enter Extra Fee: "))
            while extra < 0:
                extra = float(input("Enter Extra Fee: "))
            items.append(ExpressShipment(tc.strip(), desc, w, fee, addr, extra))
        else:
            country = input("Enter Destination Country: ")
            while country.strip() == "":
                country = input("Enter Destination Country: ")
            customs = float(input("Enter Customs Fee: "))
            while customs < 0:
                customs = float(input("Enter Customs Fee: "))
            items.append(InternationalShipment(tc.strip(), desc, w, fee, addr, country, customs))
    for s in items:
        if center.AddShipment(s):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")
    center.PrintAllShipments()
    search_code = input("Enter tracking code to search: ").strip()
    found = False
    for i in range(20):
        s = center.indexer(i)
        if s != None and s.get_tracking_code() == search_code:
            s.PrintShipment()
            found = True
            break
    if not found:
        print("Shipment not found.")
    remove_code = input("Enter tracking code to remove: ").strip()
    if center.RemoveShipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")
    center.PrintAllShipments()
main()
