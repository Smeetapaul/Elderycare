import urllib.request
import os

static_dir = r"d:\PythonProject1\elderlycare\doctor\static"
os.makedirs(static_dir, exist_ok=True)
img_path = os.path.join(static_dir, "custom_bg.jpg")

url = "https://images.unsplash.com/photo-1576765608535-5f04d1e3f289?auto=format&fit=crop&w=1600&q=80"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response, open(img_path, 'wb') as out_file:
        data = response.read()
        out_file.write(data)
    print("Background image downloaded successfully.")
except Exception as e:
    print(f"Error downloading image: {e}")
