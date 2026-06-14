import os

class Config:
SECRET_KEY = os.environ.get("SECRET_KEY", "smarttrip-secret-key")

```
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

GOOGLE_MAPS_API_KEY = os.environ.get("GOOGLE_MAPS_API_KEY")

DATABASE = "database/smarttrip.db"
```
