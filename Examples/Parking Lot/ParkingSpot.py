from Vehicle import VehicleSize, Vehicle

class ParkingSpot:
    def __init__(self, spot_id: str, size: VehicleSize):
        self.spot_id = spot_id
        self.size = size
        self.is_occupied = False
        self.parked_vehicle = None

    def get_spot_id(self):
        return self.spot_id

    def get_size(self):
        return self.size

    def get_is_occupied(self):
        return self.is_occupied

    def park_vehicle(self, vehicle: Vehicle):
        self.is_occupied = True
        self.parked_vehicle = vehicle

    def unpark_vehicle(self):
        self.is_occupied = False
        self.parked_vehicle = None

    def can_fit_vehicle(self, vehicle: Vehicle):
        if self.is_occupied:
            return False

        if vehicle.get_size() == VehicleSize.SMALL:
            return self.get_size() == VehicleSize.SMALL or self.get_size() == VehicleSize.MEDIUM
        elif vehicle.get_size() == VehicleSize.MEDIUM:
            return self.get_size() == VehicleSize.MEDIUM or self.get_size() == VehicleSize.LARGE
        elif vehicle.get_size() == VehicleSize.LARGE:
            return self.get_size() == VehicleSize.LARGE
        else:
            return False
