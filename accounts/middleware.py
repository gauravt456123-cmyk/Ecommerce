from django.shortcuts import redirect
from django.contrib.auth import logout

class StaffRestrictionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if (
            request.user.is_authenticated
            and request.user.is_staff
            and not request.path.startswith('/admin/')
        ):
            logout(request)

        response = self.get_response(request)
        return response