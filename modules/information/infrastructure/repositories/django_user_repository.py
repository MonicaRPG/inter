from django.contrib.auth.models import User

from modules.information.domain.output_ports.user_repository_interface import UserRepository


class DjangoUserRepository(UserRepository):

    def get_by_username(self, username):
        try:
            return User.objects.get(username=username)
        except User.DoesNotExist:
            return None
