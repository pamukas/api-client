# api-client

Simple HTTP API client with retry and authentication support.

## Features
- Bearer token and Basic auth support
- Automatic retry on failure
- Clean GET/POST interface

## Install
```bash
pip install -r requirements.txt
```

## Usage
```python
from client import APIClient

client = APIClient("https://api.example.com", token="your-token")
data = client.get("/users")
print(data)
```

## License
MIT
