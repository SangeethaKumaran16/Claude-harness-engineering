import json
import os
import time
from pathlib import Path
from datetime import datetime, timezone
 
# System 1: Execution Harness
 
BASE_DIR = Path(__file__).parent
STATE_DIR = BASE_DIR / "data"
TRACE_FILE = BASE_DIR / "execution_trace.jsonl"
 
STATE_DIR.mkdir(parents=True, exist_ok=True)
 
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
    """Load and validate individual task state."""
 
    file_path = STATE_DIR / f"{task_id}.json"
 
    if not file_path.exists():
        return {
            "task_id": task_id,
            "completed_steps": [],
            "status": "pending"
        }
 
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            state = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError(f"Unable to load state for {task_id}") from error
 
    valid_statuses = ["pending", "running", "failed", "completed"]
    valid_steps = next(
        (task["steps"] for task in TASKS if task["id"] == task_id),
        None
    )
 
    if (
        not isinstance(state, dict)
        or state.get("task_id") != task_id
        or not isinstance(state.get("completed_steps"), list)
        or state.get("status") not in valid_statuses
        or valid_steps is None
        or not all(
            isinstance(step, str) and step in valid_steps
            for step in state["completed_steps"]
        )
        or len(state["completed_steps"]) != len(set(state["completed_steps"]))
        or (
            state["status"] == "completed"
            and set(state["completed_steps"]) != set(valid_steps)
        )
    ):
        raise ValueError(f"Invalid state file: {task_id}")
 
    return state
 
 
def save_state(state):
    """Save task state safely using atomic replacement."""
 
    file_path = STATE_DIR / f"{state['task_id']}.json"
    temp_path = STATE_DIR / f"{state['task_id']}.tmp"
 
    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(state, file, indent=4)
        file.flush()
        os.fsync(file.fileno())
 
    os.replace(temp_path, file_path)
 
 
def record_trace(task_id, turn, status, stop_reason):
    """Record every execution turn."""
 
    trace = {
        "task_id": task_id,
        "turn": turn,
        "status": status,
        "stop_reason": stop_reason,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
 
    with open(TRACE_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(trace) + "\n")
        file.flush()
 
 
def execute_step(task, step):
    """Execute one task step."""
 
    print(f"Executing {task['name']}: {step}")
 
    # Demonstration execution.
    # Replace with actual task operation when required.
    time.sleep(1)
 
 
def execute_task(task):
    """Execute task with recovery and resume support."""
 
    task_id = task["id"]
 
    try:
        state = load_state(task_id)
    except ValueError as error:
        record_trace(task_id, 0, "failed", "execution_error")
        print(f"[ERROR] {error}")
        return "failed"
 
    if state["status"] == "completed":
        print(f"[SKIPPED] {task['name']} already completed.")
 
        record_trace(
            task_id, 0, "skipped", "task_already_completed"
        )
        return "completed"
 
    print(f"\n[RUNNING] {task['name']}")
 
    state["status"] = "running"
    save_state(state)
 
    for turn, step in enumerate(task["steps"], start=1):
 
        if step in state["completed_steps"]:
            print(f"[RESUMED] Skipping completed step: {step}")
 
            record_trace(
                task_id, turn, "skipped", "already_completed"
            )
            continue
 
        try:
            execute_step(task, step)
 
            state["completed_steps"].append(step)
            save_state(state)
 
            record_trace(
                task_id, turn, "success", "step_completed"
            )
 
        except Exception as error:
            state["status"] = "failed"
            save_state(state)
 
            record_trace(
                task_id, turn, "failed", "execution_error"
            )
 
            print(f"[ERROR] {error}")
            return "failed"
 
    state["status"] = "completed"
    save_state(state)
 
    record_trace(
        task_id,
        len(task["steps"]) + 1,
        "completed",
        "task_completed"
    )
 
    print(f"[SUCCESS] {task['name']} completed.")
 
    return "completed"
 
 
def run_harness():
    """Coordinate sequential execution and recovery."""
 
    print("=== SYSTEM 1: EXECUTION HARNESS ===")
 
    summary = {}
 
    for task in TASKS:
        summary[task["id"]] = execute_task(task)
 
    print("\n=== EXECUTION SUMMARY ===")
 
    for task in TASKS:
        print(f"{task['name']}: {summary[task['id']]}")
 
    print("\nExecution harness completed.")
 
    return summary
 
 
if __name__ == "__main__":
    run_harness()
has context menu
