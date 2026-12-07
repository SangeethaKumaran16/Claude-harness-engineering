import json
import time
from pathlib import Path
from datetime import datetime
 
# Project configuration
STATE_DIR = Path("data")
STATE_DIR.mkdir(exist_ok=True)
 
TASKS = [
    {"id": "task_1", "name": "Data Validation"},
    {"id": "task_2", "name": "Data Processing"},
    {"id": "task_3", "name": "Generate Summary"}
]
 
 
def save_state(task_id, status, result=None):
    """Save each task's state independently."""
    state = {
        "task_id": task_id,
        "status": status,
        "result": result,
        "updated_at": datetime.now().isoformat()
    }
 
    file_path = STATE_DIR / f"{task_id}.json"
 
    with open(file_path, "w") as file:
        json.dump(state, file, indent=4)
 
 
def load_state(task_id):
    """Load previously saved task state."""
    file_path = STATE_DIR / f"{task_id}.json"
 
    if file_path.exists():
        with open(file_path, "r") as file:
            return json.load(file)
 
    return None
 
 
def execute_task(task):
    """Execute an individual task with recovery support."""
 
    task_id = task["id"]
    task_name = task["name"]
 
    previous_state = load_state(task_id)
 
    if previous_state and previous_state["status"] == "completed":
        print(f"[SKIPPED] {task_name} already completed.")
        return
 
    print(f"[RUNNING] {task_name}")
 
    save_state(task_id, "running")
 
    try:
        time.sleep(1)
 
        result = f"{task_name} executed successfully"
 
        save_state(task_id, "completed", result)
 
        print(f"[SUCCESS] {result}")
 
    except Exception as error:
        save_state(task_id, "failed", str(error))
        print(f"[FAILED] {task_name}: {error}")
 
 
def run_harness():
    """Coordinate task execution and resume incomplete tasks."""
 
    print("\n=== CLAUDE HARNESS ENGINEERING ===")
    print("Starting task orchestration...\n")
 
    for task in TASKS:
        execute_task(task)
 
    print("\n=== EXECUTION SUMMARY ===")
 
    for task in TASKS:
        state = load_state(task["id"])
 
        status = state["status"] if state else "pending"
 
        print(f"{task['name']}: {status}")
 
    print("\nHarness execution completed.")
 
 
if __name__ == "__main__":
    run_harness()
