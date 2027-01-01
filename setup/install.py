import os
import urllib.request

# Core files that make up the aioble library
files = [
    "__init__.py",
    "core.py",
    "device.py",
    "server.py",
    "client.py",
    "l2cap.py",
    "security.py"
]

base_url = "https://raw.githubusercontent.com/micropython/micropython-lib/master/micropython/bluetooth/aioble/aioble/"
os.makedirs("lib/aioble", exist_ok=True)

print("Downloading aioble library files to local 'lib/aioble' folder...")

for filename in files:
    file_url = base_url + filename
    dest_path = os.path.join("lib", "aioble", filename)
    try:
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(file_url, dest_path)
    except Exception as e:
        print(f"Skipped or error on {filename}: {e}")

print("Done! Local library folder is ready.")