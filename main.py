import requests
import anthropic
import os

os.environ["ANTHROPIC_API_KEY"] = "YOUR_API_KEY_HERE"

client = anthropic.Anthropic()

sehir = "Istanbul"
url = f"https://wttr.in/{sehir}?format=j1"

response = requests.get(url)
veri = response.json()

sicaklik = veri["current_condition"][0]["temp_C"]
hava = veri["current_condition"][0]["weatherDesc"][0]["value"]

mesaj = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": f"{sehir} için hava durumu: {sicaklik}°C, {hava}. Bugün ne giymeli? Kısa öner."
        }
    ]
)

print(f"Hava: {sicaklik}°C, {hava}")
print(f"Öneri: {mesaj.content[0].text}")