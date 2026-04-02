import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='.env', override=True)

class Config:
    WIFI_SSID=os.getenv('WIFI_SSID')
    WIFI_PASSWORD=os.getenv('WIFI_PASSWORD')
    GITHUB_USERNAME=os.getenv('GITHUB_USERNAME')