from ParkingSpot import ParkingSpot
from typing import List
from Vehicle import VehicleSize, Vehicle
from collections import defaultdict
class ParkingFloor:
    def __init__(self, floor, parking_floor_dis: List[List[VehicleSize]]):
        self.spots = dict()
        self.floor = floor
        for row in range(len(parking_floor_dis)):
            for col in range(len(parking_floor_dis[row])):
                vehicle_size = parking_floor_dis[row][col]
                self.spots[f'{floor}-{row}-{col}'] = ParkingSpot(f'{floor}-{row}-{col}', vehicle_size)

    def get_available_spot(self, vehicle: Vehicle):
        available_spots = [spot for spot in self.spots.values() if not spot.get_is_occupied() and spot.can_fit_vehicle(vehicle)]
        if available_spots:
            available_spots.sort(key=lambda x: x.get_size().value)
            return available_spots[0]
        return None

    def display_availability(self):
        print(f'Showing availability for floor: {self.floor}')
        available_counts = defaultdict(int)
        for spot in self.spots.values():
            if not spot.get_is_occupied():
                available_counts[spot.get_size()] += 1
        for size in list(VehicleSize):
            print(f'{size} spots: {available_counts[size]}')

