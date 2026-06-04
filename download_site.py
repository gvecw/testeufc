import os
import urllib.request

base_url = "https://muaythai-pro-500.lovable.app"
files = [
    "/",
    "/assets/index-Bs9UBhQa.js",
    "/assets/index-Dv_VZ6nb.css",
    "/hero-mockup-oferta.webp"
]

req_headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

for f in files:
    url = base_url + f
    save_path = "." + (f if f != "/" else "/index.html")
    
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers=req_headers)
        with urllib.request.urlopen(req) as response:
            content = response.read()
            with open(save_path, 'wb') as out_file:
                out_file.write(content)
        print(f"Downloaded {url} to {save_path}")
    except Exception as e:
        print(f"Failed to download {url}: {e}")
