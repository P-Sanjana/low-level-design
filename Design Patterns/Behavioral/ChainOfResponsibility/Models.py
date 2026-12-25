class Request:
    def __init__(self, user=None, token=None, data=None):
        self.user = user
        self.token = token
        self.data = data

class Response:
    def __init__(self, status_code, message):
        self.status_code = status_code
        self.message = message

