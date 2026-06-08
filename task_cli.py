import json 
import sys 
import os 
from datetime import datetime

TASKS_FILE = 'tasks.json' 

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)
    
def save_tasks(tasks): 
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)
        
        
def main():
    if len(sys.argv) < 2:
        print("Please provide a command.")
        return 
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    if command == "add":
        if len(args) < 2:
            print("Usage: add <task> <description>")
            return
        task_name = args[0]
        description = " ".join(args[1:])
        add_task(task_name, description)
    
    elif command == "list":
        list_tasks(args[0] if args else None)
    
    elif command == "delete":
        if len(args) < 1:
            print("Usage: delete <id>")
            return
        task_id = int(args[0])
        delete_task(task_id)
    
    elif command == "mark":
        if len(args) < 2:
            print("Usage: mark <id> <status>")
            return 
        task_id = int(args[0])
        new_status = args[1]
        if new_status not in ["todo", "in-progress", "done"]:
            print("Status must be one of: todo, in-progress, done")
            return
        mark_task(task_id, new_status)
        
    elif command == "update":
        if len(args) < 3:
            print(f"Usage : udpate <id> <task> <description>")
            return
        task_id = int(args[0])
        new_task_name = args[1]
        new_description = " ".join(args[2:])
        update_task(task_id, new_task_name, new_description)
        
    elif command == "help":
        show_help()
        
    else:
        print("Unknown command:", command)
        
def add_task(task_name, description):
    tasks = load_tasks()
    new_id = tasks[-1]["id"] + 1 if tasks else 1 
    now = datetime.now().isoformat()
    
    new_task = {
        "id" : new_id,
        "task" : task_name, # Short title
        "description" : description,  #detailed description 
        "status" : "todo",
        "createdAt" : now, 
        "updatedAt" : now, 
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {new_id})")
    
def list_tasks(filter_status=None):
    tasks = load_tasks()
    if filter_status:
        tasks = [t for t in tasks if t["status"] == filter_status]
        
    for t in tasks:
        print(f"{t['id']} : {t['task']} [{t['status']}]")
        print(f" Description: {t['description']}")
        
        
def delete_task(task_id):
    tasks = load_tasks()
    updated_tasks = [t for t in tasks if t["id"] != task_id]
    
    if len(updated_tasks) == len(tasks):
        print(f"Task with ID {task_id} not found.")
        return
    save_tasks(updated_tasks)
    print(f"Task {task_id} deleted successfully.")
    
def mark_task(task_id, new_status):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["status"] = new_status
            t["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} marked as {new_status}.")
            return
    print(f"Task with ID {task_id} not found.") 
    
def update_task(task_id, new_task_name, new_description):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["task"] = new_task_name
            t["description"] = new_description
            t["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully.")
            return 
    print(f"Task with ID {task_id} not found.")
    
def show_help():
    print("Available commands:")
    print("1  add <task> <description> - Add a new task")
    print("2. list [status] - List all tasks or filter by status")
    print("3. delete <id> - Delete a task")
    print("4. mark <id> <status> - Update the status of a task")
    print("5. update <id> <task> <description> - Update a task")
    print("6. help - Show this help message")

if __name__ == "__main__":
    main()
    
    
    

