class LoginUser:

    def __init__(self, user_repo, token_service):
        self.user_repo = user_repo
        self.token_service = token_service

    def execute(self, username, password):
        user = self.user_repo.get_by_username(username)

        if not user or not user.check_password(password):
            raise Exception("Credenciales inválidas")

        return self.token_service.generate(user.id)
