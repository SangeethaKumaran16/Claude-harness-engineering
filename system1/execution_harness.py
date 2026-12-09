import json
import os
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
    """Load and validate an individual task state."""
 
    file_path = STATE_DIR / f"{task_id}.json"
 
    if not file_path.exists():
        return {
            "task_id": task_id,
            "completed_steps": [],
            "status": "pending"
        }
 
    with open(file_path, "r", encoding="utf-8") as file:
        state = json.load(file)
 
    if (
        state.get("task_id") != task_id
        or not isinstance(state.get("completed_steps"), list)
        or state.get("status") not in
        ("pending", "running", "failed", "completed")
    ):
        raise ValueError(f"Invalid state file for {task_id}")
 
    return state
 
 
def save_state(state):
    """Save task state atomically."""
 
    file_path = STATE_DIR / f"{state['task_id']}.json"
    temp_path = STATE_DIR / f"{state['task_id']}.tmp"
 
    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(state, file, indent=4)
        file.flush()
        os.fsync(file.fileno())
 
    os.replace(temp_path, file_path)
 
 
def record_trace(task_id, turn, status, stop_reason):
    """Record every execution event."""
 
    trace = {
        "task_id": task_id,
        "turn": turn,
        "status": status,
        "stop_reason": stop_reason,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
 
    with open(TRACE_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(trace) + "\n")
 
 
def execute_step(task, step):
    """
    Execute one task step.
    Replace this demonstration logic with actual task operations.
    """
 
    print(f"Executing: {task['name']} - {step}")
 
 
def execute_task(task):
    """Execute a task with recovery and resume support."""
 
    task_id = task["id"]
    state = load_state(task_id)
 
    if state["status"] == "completed":
        print(f"[SKIPPED] {task['name']} already completed.")
 
        record_trace(
            task_id,
            0,
            "skipped",
            "task_already_completed"
        )
        return state["status"]
 
    print(f"\n[RUNNING] {task['name']}")
 
    state["status"] = "running"
    save_state(state)
 
    for turn, step in enumerate(task["steps"], start=1):
 
        if step in state["completed_steps"]:
            print(f"[RESUMED] Skipping completed step: {step}")
 
            record_trace(
                task_id,
                turn,
                "skipped",
                "already_completed"
            )
            continue
 
        try:
            execute_step(task, step)
 
            if step not in state["completed_steps"]:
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
            return state["status"]
 
    state["status"] = "completed"
    save_state(state)
 
    record_trace(
        task_id,
        len(task["steps"]) + 1,
        "completed",
        "task_completed"
    )
 
    print(f"[SUCCESS] {task['name']} completed.")
 
    return state["status"]
 
 
def run_harness():
    """Coordinate sequential execution and recovery."""
 
    print("=== SYSTEM 1: EXECUTION HARNESS ===")
 
    summary = {}
 
    for task in TASKS:
        summary[task["id"]] = execute_task(task)
 
    print("\n=== EXECUTION SUMMARY ===")
 
    for task in TASKS:
        status = summary[task["id"]]
        print(f"{task['name']}: {status}")
 
    print("\nExecution harness completed.")
 
    return summary
 
 
if __name__ == "__main__":
    run_harness()
