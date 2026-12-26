from ParkingFloor import ParkingFloor
from typing import Dict
from ParkingTicket import ParkingTicket
from FeeStrategy import FeeStrategy, FlatRateFeeStrategy
from ParkingStrategy import ParkingStrategy, NearestFirstStrategy
from Vehicle import Vehicle
class ParkingLot:
    __instance = None

    def __init__(self, floors, parking_lot_dis):
        if ParkingLot.__instance is not None:
            raise Exception("Use get_instance method()")
        self.floor_count = floors
        self.floors = [ParkingFloor(i, parking_lot_dis[i]) for i in range(floors)]
        self.active_tickets: Dict[str, ParkingTicket] = {}
        self.fee_strategy = FlatRateFeeStrategy()
        self.parking_strategy = NearestFirstStrategy()

    @staticmethod
    def get_instance(floors, parking_lot_dis):
        if ParkingLot.__instance is None:
            ParkingLot.__instance = ParkingLot(floors, parking_lot_dis)
        return ParkingLot.__instance

    def set_fee_strategy(self, fee_strategy: FeeStrategy):
        self.fee_strategy = fee_strategy

    def set_parking_strategy(self, parking_strategy: ParkingStrategy):
        self.parking_strategy = parking_strategy

    def display_availability(self):
        for floor in self.floors:
            floor.display_availability()

    def park_vehicle(self, vehicle: Vehicle):
        spot = self.parking_strategy.find_spot(self.floors, vehicle)
        if spot:
            spot.park_vehicle(vehicle)
            ticket = ParkingTicket(vehicle, spot)
            self.active_tickets[vehicle.get_license_number()] = ticket
            print(f'Vehicle {vehicle.get_license_number()} is parked at {spot.get_spot_id()}')
            return ticket
        else:
            print(f'No available spots for Vehicle {vehicle.get_license_number()}')
            return None

    def unpark_vehicle(self, license_number: str):
        ticket = self.active_tickets[license_number]
        if ticket:
            ticket.get_spot().unpark_vehicle()
            ticket.set_exit_time()
            fee = self.fee_strategy.calculate_fee(ticket)
            print(f'Vehicle {license_number} unparked from spot {ticket.get_spot().get_spot_id()}')
            return fee
        else:
            print(f'Ticket not found for vehicle {license_number}')
            return None
