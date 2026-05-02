import jwt
from datetime import datetime, timedelta

from django.conf import settings

from modules.information.domain.output_ports.token_service_interface import TokenService


class JWTService(TokenService):

    def generate(self, user_id):
        payload = {
            "user_id": user_id,
            "exp": datetime.utcnow() + timedelta(hours=1),
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")

    def validate(self, token):
        try:
            return jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        except Exception:
            return None
