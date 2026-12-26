from abc import ABC, abstractmethod
from Vehicle import Vehicle, VehicleSize
from ParkingFloor import ParkingFloor
from typing import List
class ParkingStrategy(ABC):
    @abstractmethod
    def find_spot(self, floors: List[ParkingFloor], vehicle: Vehicle):
        pass

class NearestFirstStrategy(ParkingStrategy):
    def find_spot(self, floors: List[ParkingFloor], vehicle: Vehicle):
        for floor in floors:
            spot = floor.get_available_spot(vehicle)
            return spot
        return None

class FarthestFitStrategy(ParkingStrategy):
    def find_spot(self, floors: List[ParkingFloor], vehicle: Vehicle):
        floors = list(reversed(floors))
        for floor in floors:
            spot = floor.get_available_spot(vehicle)
            return spot
        return None

class BestFitStrategy(ParkingStrategy):
    def find_spot(self, floors: List[ParkingFloor], vehicle: Vehicle):
        best_spot = None
        for floor in floors:
            spot = floor.get_available_spot(vehicle)
            if spot is not None:
                if best_spot is None:
                    best_spot = spot
                else:
                    if spot.get_size().value < best_spot.get_size().value:
                        best_spot = spot
        return best_spot
