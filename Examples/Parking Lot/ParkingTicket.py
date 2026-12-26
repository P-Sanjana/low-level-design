import uuid
import time
from Vehicle import Vehicle
from ParkingSpot import ParkingSpot

class ParkingTicket:
    def __init__(self, vehicle: Vehicle, spot: ParkingSpot):
        self.ticket_id = str(uuid.uuid4())
        self.vehicle = vehicle
        self.spot = spot
        self.start_time = int(time.time())
        self.exit_time = 0

    def get_ticket_id(self):
        return self.ticket_id

    def get_vehicle(self):
        return self.vehicle

    def get_spot(self):
        return self.spot

    def get_start_time(self):
        return self.start_time

    def get_exit_time(self):
        return self.exit_time

    def set_exit_time(self):
        self.exit_time = int(time.time())