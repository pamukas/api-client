import os
from dotenv import load_dotenv

load_dotenv()

class BearerAuth:
    def __init__(self, token: str = None):
        self.token = token or os.getenv("API_TOKEN", "")

    def header(self) -> dict:
        return {"Authorization": f"Bearer {self.token}"}

class BasicAuth:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password

    def credentials(self) -> tuple:
        return (self.username, self.password)
