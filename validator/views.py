from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .utils import validate_jwt
from django.views.generic import TemplateView

class IndexView(TemplateView):
    template_name = "index.html"

class JWTValidateView(APIView):
    def post(self, request):
        token = request.data.get("token", "").strip()
        secret = request.data.get("secret", "").strip() or None

        if not token:
            return Response(
                {"error": "Поле 'token' обязательно"},
                status=status.HTTP_400_BAD_REQUEST
            )

        result = validate_jwt(token, secret)
        return Response(result)
    