import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from auth import BearerAuth

class APIClient:
    def __init__(self, base_url: str, token: str = None, retries: int = 3):
        self.base_url = base_url.rstrip("/")
        self.auth = BearerAuth(token)
        self.session = self._build_session(retries)

    def _build_session(self, retries: int) -> requests.Session:
        session = requests.Session()
        retry = Retry(total=retries, backoff_factor=0.5)
        adapter = HTTPAdapter(max_retries=retry)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        return session

    def get(self, path: str, params: dict = None) -> dict:
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.get(url, headers=self.auth.header(), params=params)
        response.raise_for_status()
        return response.json()

    def post(self, path: str, data: dict = None) -> dict:
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.post(url, headers=self.auth.header(), json=data)
        response.raise_for_status()
        return response.json()
