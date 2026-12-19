"""Observation script for EDITH - monitors logs and status."""
import os
import time
from datetime import datetime

HISTORY_PATH = "history.md"

def observe():
    """Tail the history.md log file for new entries."""
    print(f"[Observe] Monitoring {HISTORY_PATH}...")
    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as f:
            f.seek(0, 2)  # Go to end of file
            while True:
                line = f.readline()
                if line:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] {line.strip()}")
                time.sleep(1)
    except KeyboardInterrupt:
        print("\n[Observe] Stopped.")

if __name__ == "__main__":
    observe()
