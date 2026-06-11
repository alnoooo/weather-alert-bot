import os
import requests
import smtplib
from email.message import EmailMessage

# Environment Variables
API_KEY = os.getenv("OPENWEATHER_API_KEY")  
EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")

CITY = "Thiruvananthapuram"

# Weather API URL
url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={CITY}"
    f"&appid={API_KEY}"
    f"&units=metric"
)

response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()

temp = data["main"]["temp"]
weather = data["weather"][0]["main"]

print(f"Temperature: {temp}°C")
print(f"Condition: {weather}")

alert = False

if temp > 35:
    alert = True

if weather.lower() == "rain":
    alert = True

if alert:

    msg = EmailMessage()

    msg["Subject"] = "Weather Alert"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    msg.set_content(
        f"""
Weather Alert

Temperature: {temp}°C
Condition: {weather}
"""
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            EMAIL,
            PASSWORD
        )

        smtp.send_message(msg)

    print("Alert Sent")

else:
    print("No Alert Needed")