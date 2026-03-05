import argparse
import os
import json
import sys

parser = argparse.ArgumentParser()
parser.add_argument("task", type=str, nargs="?", help="Task to add")
# nargs = "?" is a positional argument
args = parser.parse_args()


TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return json.load(file)

def save_task(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=2)

if len(sys.argv) == 1:
  parser.print_help(sys.stderr)
  sys.exit(1)

# Checks if args passed in - if not return error

loaded_tasks = load_tasks()

if args.task:
  if len(loaded_tasks) == 0:
     new_id = 1
  elif len(loaded_tasks) >= 1:
    new_id = loaded_tasks[-1]["id"] + 1
  loaded_tasks.append({"id": new_id, "task": args.task, "done": False})
  save_task(loaded_tasks)
    
  print(f"Task {args.task} added with ID of {new_id}")