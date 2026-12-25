from Handlers import AuthenticationHandler, AuthorizationHandler, ValidationHandler, BusinessHandler
from Models import Request
if __name__ == '__main__':
    authentication = AuthenticationHandler()
    authorization = AuthorizationHandler()
    validation = ValidationHandler()
    business = BusinessHandler()

    authentication.set_next(authorization)
    authorization.set_next(validation)
    validation.set_next(business)

    request = Request('ADMIN', '123ABC', {'id': 1})
    response = authentication.handle(request)
    print('Response: status_code = ', response.status_code, ', message = ', response.message, '\n')

    request = Request('USER', '123ABC', {'id': 1})
    response = authentication.handle(request)
    print('Response: status_code = ', response.status_code, ', message = ', response.message)





