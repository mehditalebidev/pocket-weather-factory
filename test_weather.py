"""Small offline smoke check: python test_weather.py (requires Chromium)."""
from pathlib import Path
import re
import subprocess


page = Path(__file__).with_name("index.html").as_uri()
cases = [
    ("temp=30&cloud=5&rain=100&wind=0&time=0&mist=0", "A Mild Tuesday", "--flowers: 1", True),
    ("temp=12&cloud=100&rain=100&wind=10&time=60&mist=0", "Rain at Lantern Hour", "--puddles: 1", False),
    ("temp=-15&cloud=100&rain=100&wind=12&time=0&mist=0", "The Great Snowfall", "--snow: 1", False),
    ("temp=-15&cloud=100&rain=100&wind=90&time=90&mist=0", "The Great Snowstorm", "--snow: 1", False),
    ("temp=12&cloud=10&rain=0&wind=0&time=0&mist=100", "The Valley Disappears", "--mist: 0.95", True),
]

for hash_values, name, variable, disabled in cases:
    result = subprocess.run(
        ["chromium", "--headless", "--no-sandbox", "--disable-gpu", "--dump-dom", f"{page}#{hash_values}"],
        capture_output=True, text=True, check=True,
    )
    html = result.stdout
    assert f'id="weather-name">{name}</strong>' in html, hash_values
    assert variable in html, hash_values
    button = re.search(r'<button[^>]+id="lightning"[^>]*>', html).group()
    assert ("disabled" in button) == disabled, hash_values
    assert '<path' in html[html.index('id="particles"'):html.index('id="silhouettes"')], hash_values

print("Five shared forecasts restore correctly: clear, rain, snow, storm, and mist.")
