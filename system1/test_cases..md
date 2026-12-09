System 1 – Execution Harness: 30 Test Cases
Purpose: Validate the mentor's System 1 requirements: sequential task execution, independent task state, persistence, crash recovery/resume, skipping completed work, execution status, trace logging, stop reasons and execution summary.
Test framework: pytest (the repository's requirement.txt lists pytest).
Test case matrix
Test ID
Scenario
Test steps
Expected result
TC-01
New task state
Load a task with no state JSON file.
Returns pending status and an empty completed_steps list.
TC-02
Load saved state
Create a valid task JSON file and load it.
Returns the saved values correctly.
TC-03
Separate task files
Save state for task_A and task_B.
Creates separate JSON files for both tasks.
TC-04
State round trip
Save a state and load it again.
Loaded state matches the saved state.
TC-05
Temporary-file cleanup
Save a state using the temporary-file approach.
Final JSON exists; temporary file is not left behind.
TC-06
Valid trace JSON
Write one trace record.
The JSONL line can be parsed as JSON.
TC-07
Required trace fields
Inspect a written trace record.
Contains task_id, turn, status, stop_reason and timestamp.
TC-08
Trace timestamp
Parse the timestamp from a trace record.
Timestamp is valid ISO date-time text.
TC-09
Sequential steps
Execute a task with three steps.
All steps execute in their configured order.
TC-10
Persist each step
Execute a two-step task and reload state.
Both completed steps are saved.
TC-11
Task completion
Execute all steps in a task.
Task status becomes completed.
TC-12
Success trace per step
Execute a two-step task.
Each successful step has a success trace record.
TC-13
Task completion trace
Execute a one-step task.
A completed record with task_completed stop reason is written.
TC-14
Skip completed step
Pre-save the first step as completed, then execute the task.
First step is skipped; remaining step executes.
TC-15
Skip completed task
Pre-save task status as completed, then execute it.
Task is reported as already completed.
TC-16
No execution for completed task
Make step execution fail if called, then execute a completed task.
No step is executed again.
TC-17
Failure status
Simulate an exception during a step.
Task status becomes failed.
TC-18
Failure trace
Simulate a step exception.
Trace contains failed status and execution_error stop reason.
TC-19
Do not persist failed step
Fail during the first step.
Failed step is not added to completed_steps.
TC-20
Resume after interruption
Complete step one, fail on step two, then rerun.
Rerun skips step one and resumes from step two.
TC-21
State isolation
Execute task_A and inspect task_B state.
Executing task_A does not modify task_B state.
TC-22
Task orchestration order
Run three configured tasks.
Tasks are passed for execution in configured order.
TC-23
Execution summary
Run two tasks to completion.
Summary displays the status of each task.
TC-24
Repeated harness run
Run the same harness twice with persisted state.
Completed steps are not executed again on the second run.
TC-25
Trace append behavior
Write two trace records.
Both records remain in the JSONL file.
TC-26
Empty task
Execute a task with no steps.
Task completes without a step execution.
TC-27
Reload completed state
Complete a task and reload its JSON state.
Completed steps and completed status remain saved.
TC-28
First-run state creation
Execute a task with no existing state file.
A new task state JSON file is created.
TC-29
Corrupted state JSON
Create an invalid JSON state file and load it.
Current code's JSON decoding behavior is exposed; robust recovery should be reviewed.
TC-30
Trace task and turn identity
Execute a three-step task and inspect success records.
Each success record has the correct task ID and turn number.
has context menu
