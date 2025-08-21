import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path="C:\\Users\\Lenevo\\Desktop\\python\\Payment_integrationAPI\\Keys.env")

class Config:
    FLASK_SECRET_KEY = os.getenv("flask_secret_key")
    JWT_SECRET_KEY = os.getenv("jwt_secret_key")  # Used by Flask-JWT-Extended
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI")
    CHAPA_SECRATE_KEY = os.getenv("CHAPA_SECRATE_KEY")
    CHAPApp_Key= os.getenv("CHAPApp_Key")
    

   # print("JWT Secret Key:", JWT_SECRET_KEY)
    #print("Database URI:", SQLALCHEMY_DATABASE_URI)
