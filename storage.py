import json
import os
import time

FILE= "data.json"
BACKUP=f"backup_{int(time.time())}.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        f.write(json.dumps({
            "start_time": None,
            "paused": False,
            "elapsed_before_pause": 0,
            "adjustments": [],
            "history": []
        }))

def load_state():
    with open(FILE, "r") as f:
        return json.load(f)
    
def save_state(state):
    with open(FILE, "w") as f:
        json.dump(state, f, indent=4)

    with open(BACKUP, "w") as b:
        json.dump(state, b, indent=4)
        