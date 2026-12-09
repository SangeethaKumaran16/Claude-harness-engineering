import json
import time
from pathlib import Path
from datetime import datetime
 
# System 1: Execution Harness
BASE_DIR = Path(__file__).parent
STATE_DIR = BASE_DIR / "data"
TRACE_FILE = BASE_DIR / "execution_trace.jsonl"
 
STATE_DIR.mkdir(exist_ok=True)
 
TASKS = [
    {
        "id": "task_1",
        "name": "Data Validation",
        "steps": ["Validate input", "Check required fields"]
    },
    {
        "id": "task_2",
        "name": "Data Processing",
        "steps": ["Read data", "Process records"]
    },
    {
        "id": "task_3",
        "name": "Generate Summary",
        "steps": ["Calculate results", "Generate report"]
    }
]
 
 
def load_state(task_id):
    """Load previously saved state for an individual task."""
    file_path = STATE_DIR / f"{task_id}.json"
 
    if file_path.exists():
        with open(file_path, "r") as file:
            return json.load(file)
 
    return {
        "task_id": task_id,
        "completed_steps": [],
        "status": "pending"
    }
 
 
def save_state(state):
    """Save task state independently and safely."""
    file_path = STATE_DIR / f"{state['task_id']}.json"
    temp_path = STATE_DIR / f"{state['task_id']}.tmp"
 
    with open(temp_path, "w") as file:
        json.dump(state, file, indent=4)
        file.flush()
 
    temp_path.replace(file_path)
 
 
def record_trace(task_id, turn, status, stop_reason):
    """Record execution details for every turn."""
    trace = {
        "task_id": task_id,
        "turn": turn,
        "status": status,
        "stop_reason": stop_reason,
        "timestamp": datetime.now().isoformat()
    }
 
    with open(TRACE_FILE, "a") as file:
        file.write(json.dumps(trace) + "\n")
 
 
def execute_task(task):
    """Execute a task with recovery and resume support."""
 
    task_id = task["id"]
    state = load_state(task_id)
 
    if state["status"] == "completed":
        print(f"[SKIPPED] {task['name']} already completed.")
        return
 
    print(f"\n[RUNNING] {task['name']}")
 
    state["status"] = "running"
    save_state(state)
 
    for turn, step in enumerate(task["steps"], start=1):
 
        if step in state["completed_steps"]:
         record_trace(
          task_id,
          turn,
          "skipped",
          "already_completed"
         )
            continue
 
        try:
            print(f"Turn {turn}: {step}")
 
            # Execute the current step
            time.sleep(1)
 
            state["completed_steps"].append(step)
            save_state(state)
 
            record_trace(
                task_id,
                turn,
                "success",
                "step_completed"
            )
 
        except Exception as error:
 
            state["status"] = "failed"
            save_state(state)
 
            record_trace(
                task_id,
                turn,
                "failed",
                "execution_error"
            )
 
            print(f"[ERROR] {error}")
            return
 
    state["status"] = "completed"
    save_state(state)
 
    record_trace(
        task_id,
        len(task["steps"]) + 1,
        "completed",
        "task_completed"
    )
 
    print(f"[SUCCESS] {task['name']} completed.")
 
 
def run_harness():
    """Coordinate execution and recovery of all tasks."""
 
    print("=== SYSTEM 1: EXECUTION HARNESS ===")
 
    for task in TASKS:
        execute_task(task)
 
    print("\n=== EXECUTION SUMMARY ===")
 
    for task in TASKS:
        state = load_state(task["id"])
        print(f"{task['name']}: {state['status']}")
 
    print("\nExecution harness completed.")
 
 
if __name__ == "__main__":
    run_harness()
