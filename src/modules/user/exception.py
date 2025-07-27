from rest_framework.exceptions import APIException
from rest_framework.views import exception_handler
from rest_framework import status


class UserNotFound(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'Користувача не знайдено.'
    default_code = 'user_not_found'