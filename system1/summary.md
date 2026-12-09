System 1 – Execution Harness
Objective
Implement an execution harness that coordinates task execution and supports recovery after interruptions.
Key Features
Task orchestration
Independent task execution
State persistence
Crash recovery
Resume incomplete tasks
Execution status tracking
Implementation
The execution logic is implemented in execution_harness.py.
Expected Outcome
The harness should execute tasks, save their individual states, and resume incomplete tasks without repeating completed tasks.
Evidence
Execution summary and per-turn stop_reason records will be maintained as required.
