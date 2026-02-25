"""Configure application settings such as the database URI, secret key, etc."""

import socket

TEAM = "team26"

# Determine whether connecting from on/off campus
try:
    socket.gethostbyname("data.cs.jmu.edu")
    HOST = "data.cs.jmu.edu"
except socket.gaierror:
    HOST = "localhost"


# See https://flask-appbuilder.readthedocs.io/en/latest/config.html

SQLALCHEMY_DATABASE_URI = f"postgresql+psycopg://{TEAM}@{HOST}/{TEAM}"

SECRET_KEY = "45466c36c0e7045f76d8f088bec829b5af3a01b0ba66565a6614158176db4e8f"

AUTH_TYPE = 1  # Database style (user/password)

APP_NAME = "Monthly Wrapped"

APP_THEME = "layout.css"