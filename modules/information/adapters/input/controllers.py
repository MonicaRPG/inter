from openpyxl import Workbook
from django.http import HttpResponse
from rest_framework import serializers
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework.views import APIView

from modules.information.domain.input_ports.login_user_use_case import LoginUser
from modules.information.infrastructure.jwt_service import JWTService
from modules.information.infrastructure.repositories.django_user_repository import (
    DjangoUserRepository,
)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class IsAuthenticatedJWT(BasePermission):

    def has_permission(self, request, view):
        auth = request.headers.get("Authorization")

        if not auth:
            return False

        token = auth.replace("Bearer ", "")
        payload = JWTService().validate(token)

        if not payload:
            return False

        request.user_id = payload["user_id"]
        return True


class LoginView(APIView):

    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        use_case = LoginUser(
            DjangoUserRepository(),
            JWTService(),
        )

        try:
            token = use_case.execute(
                serializer.validated_data["username"],
                serializer.validated_data["password"],
            )
            return Response({"token": token})
        except Exception as e:
            return Response({"error": str(e)}, status=401)


class ReporteView(APIView):
    permission_classes = [IsAuthenticatedJWT]

    def get(self, request):

        data = [
            {"nombre": "Juan", "edad": 30},
            {"nombre": "Ana", "edad": 25},
        ]

        wb = Workbook()
        ws = wb.active

        ws.append(["Nombre", "Edad"])

        for item in data:
            ws.append([item["nombre"], item["edad"]])

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = 'attachment; filename="reporte.xlsx"'

        wb.save(response)
        return response
