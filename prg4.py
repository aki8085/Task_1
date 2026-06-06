import os
import platform
import sys
print("=" * 50)
print("         DETAILED SYSTEM INFORMATION")
print("=" * 50)
print(f"Operating System  : {platform.system()} {platform.release()}")
print(f"OS Version        : {platform.version()}")
print(f"Machine Type      : {platform.machine()}")
username = os.environ.get("USER") or os.environ.get("USERNAME") or "Unknown"
print(f"Current Username  : {username}")
print(f"Working Directory : {os.getcwd()}")
print(f"Python Version    : {sys.version.split()[0]}")
print(f"Python Executable : {sys.executable}")
print("=" * 50)