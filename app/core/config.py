from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
  JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
  JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

settings = Settings()

