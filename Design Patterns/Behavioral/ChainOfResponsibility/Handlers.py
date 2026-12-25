from MiddlewareHandler import MiddlewareHandler
from Models import Response
class AuthenticationHandler(MiddlewareHandler):
    def handle(self, request):
        if not request.token:
            return Response(400, 'Unauthorized: Missing token')
        print('Authentication passed')
        return self.forward(request)


class AuthorizationHandler(MiddlewareHandler):
    def handle(self, request):
        if request.user != 'ADMIN':
            return Response(403, 'Forbidden: Insufficient permissions')
        print('Authorization passed')
        return self.forward(request)

class ValidationHandler(MiddlewareHandler):
    def handle(self, request):
        if not request.data:
            return Response(400, 'Bad request:  Missing data')
        print('Validation passed')
        return self.forward(request)

class BusinessHandler(MiddlewareHandler):
    def handle(self, request):
        return Response(200, 'Business logic executed successfully')
