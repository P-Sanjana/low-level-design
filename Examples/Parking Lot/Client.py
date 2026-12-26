from ParkingLot import ParkingLot
from FeeStrategy import VehicleBasedFeeStrategy
from ParkingStrategy import BestFitStrategy
from Vehicle import Bike, Car, Truck, VehicleSize
class Client:
    @staticmethod
    def main():
        parking_lot_dis = [[[VehicleSize.SMALL, VehicleSize.MEDIUM, VehicleSize.LARGE], [VehicleSize.MEDIUM, VehicleSize.LARGE, VehicleSize.MEDIUM]], [[VehicleSize.SMALL, VehicleSize.LARGE], [VehicleSize.MEDIUM]]]
        parking_lot = ParkingLot.get_instance(len(parking_lot_dis), parking_lot_dis)

        parking_lot.set_parking_strategy(BestFitStrategy())
        parking_lot.set_fee_strategy(VehicleBasedFeeStrategy())
        parking_lot.display_availability()

        bike1 = Bike('B1')
        car1 = Car('C1')
        truck1 = Truck('T1')
        bike2 = Bike('B2')

        bike1_ticket = parking_lot.park_vehicle(bike1)
        car1_ticket = parking_lot.park_vehicle(car1)
        truck1_ticket = parking_lot.park_vehicle(truck1)

        parking_lot.display_availability()

        bike2_ticket = parking_lot.park_vehicle(bike2)

        parking_lot.display_availability()

        bike3 = Bike('B3')
        bike3_ticket = parking_lot.park_vehicle(bike3)

        if bike1_ticket is not None:
            fee = parking_lot.unpark_vehicle('B1')
            if fee:
                print(f'Bike B1 is unparked, Fee: ${fee:.2f}')
        parking_lot.display_availability()

if __name__ == '__main__':
    Client.main()



