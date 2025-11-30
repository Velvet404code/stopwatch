import time
from storage import load_state, save_state
from fastapi import FastAPI

app = FastAPI()
@app.get("/status")
def status():
    from timer import get_elapsed
    return {"elapsed_seconds": get_elapsed()}

@app.post("/start")
def api_start():
    from timer import starttimer
    return {"message": starttimer()}

@app.post("/pause")
def api_pause():
    from timer import pause_timer
    return {"message": pause_timer()}

@app.post("/resume")
def api_resume():
    from timer import resume_timer
    return {"message": resume_timer()}

@app.post("/adjust")
def api_adjust(seconds: int):
    from timer import adjust_time
    return {"message": adjust_time(seconds)}

@app.post("/undo")
def api_undo():
    from timer import undo_last_adjustment
    return {"message": undo_last_adjustment()}
