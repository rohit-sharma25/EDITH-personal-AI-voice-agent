"""Deployment script for EDITH - prepares environment for production."""
import os
import sys
import subprocess

def deploy():
    """Check environment and install dependencies."""
    print("[Deploy] Checking environment...")

    # Check Python version
    print(f"[Deploy] Python: {sys.version}")

    # Check venv
    venv_python = "venv/Scripts/python.exe"
    if not os.path.exists(venv_python):
        print("[Deploy] Warning: venv not found. Creating...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)

    # Install requirements
    if os.path.exists("requirements.txt"):
        print("[Deploy] Installing requirements...")
        subprocess.run([venv_python, "-m", "pip", "install", "-r", "requirements.txt"], check=True)

    # Check .env
    if not os.path.exists(".env"):
        print("[Deploy] .env not found. Copy .env.example to .env and fill in keys.")
        if os.path.exists(".env.example"):
            print("[Deploy] .env.example found. Please copy it to .env")

    print("[Deploy] Done.")

if __name__ == "__main__":
    deploy()
