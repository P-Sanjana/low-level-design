from abc import ABC, abstractmethod
from ParkingTicket import ParkingTicket
from Vehicle import VehicleSize


class FeeStrategy(ABC):
    @abstractmethod
    def calculate_fee(self, ticket: ParkingTicket):
        pass


class FlatRateFeeStrategy(FeeStrategy):
    RATE_PER_HOUR = 10.0

    def calculate_fee(self, ticket: ParkingTicket):
        duration = ticket.get_exit_time() - ticket.get_start_time()
        hours = (duration // 60 * 60) + 1
        return hours * self.RATE_PER_HOUR


class VehicleBasedFeeStrategy(FeeStrategy):
    HOURLY_RATES = {
        VehicleSize.SMALL: 10.0,
        VehicleSize.MEDIUM: 15.0,
        VehicleSize.LARGE: 20.0
    }

    def calculate_fee(self, ticket: ParkingTicket):
        duration = ticket.get_exit_time() - ticket.get_start_time()
        hours = (duration // 60 * 60) + 1
        return hours * self.HOURLY_RATES[ticket.get_vehicle().get_size()]
