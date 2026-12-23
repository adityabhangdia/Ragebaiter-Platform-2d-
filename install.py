# install.py
import sys
import subprocess

print("Installing game server files...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "fastapi", "uvicorn"])
print("Installation successful! You can now run main.py")
