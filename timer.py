import time
import json
from storage import load_state, save_state

def starttimer():
    state= load_state()
    if state["starttime"] is None:
        state["starttime"]=time.time()
        save_state(state)
        return "Timer started."
    return "Timer already running. Would you like to start another timer?"

def pause_timer():
    state=load_state()
    if not state["paused"]:
        state["paused"]=True
        state["elapsed_before_pause"]+=time.time()-state["starttime"]
        save_state(state)
        return "Timer Paused"
    return "Already paused. Like to know for how long it was paused?"

def resume_timer():
    state=load_state()
    if state["paused"]:
        state["paused"]=False
        state["starttime"]=time.time()
        save_state(state)
        return "timer resumed"
    return "Timer isn't paused."

def adjust_time(seconds):
    state=load_state()
    state["adjustments"].append(seconds)
    state["history"].append(seconds)
    save_state(state)
    return f"Adjusted by {seconds} seconds"

def undo_last_adjustment():
    state=load_state()
    if state["history"]:
        last=state["history"].pop()
        state["adjustments"].remove(last)
        save_state(state)
        return f"Undid adjustment of {last} seconds"
    return "no adjustments to undo"

def get_elapsed():
    state=load_state()
    base=state["elapsed_before_pause"]
    if not state["paused"] and state["start_time"]:
        base += time.time()-state["start_time"]
        
    return base+sum(state["adjsutments"])