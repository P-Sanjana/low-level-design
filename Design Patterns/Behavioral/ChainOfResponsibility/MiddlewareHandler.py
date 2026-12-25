from abc import ABC, abstractmethod
class MiddlewareHandler(ABC):
    def __init__(self):
        self.next = None

    def set_next(self, next_handler):
        self.next = next_handler

    def forward(self, request):
        if self.next:
            return self.next.handle(request)

    @abstractmethod
    def handle(self, request):
        pass

