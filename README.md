# Task Tracker CLI

A lightweight command-line task manager written in Python. Tasks are stored locally in a JSON file, so your data stays on your machine with no database or external dependencies.

## Requirements

- Python 3.6 or later

## Getting Started

Clone or download this repository, then run commands from the project directory.

### Windows

Use the included batch wrapper:

```bash
task.bat help
```

### Direct Python

```bash
python task_cli.py help
```

## Commands

| Command | Description |
|---------|-------------|
| `add <task> <description>` | Create a new task |
| `list [status]` | List all tasks, or filter by status |
| `delete <id>` | Delete a task by ID |
| `mark <id> <status>` | Update a task's status |
| `update <id> <task> <description>` | Update a task's title and description |
| `help` | Show available commands |

### Status values

Tasks can have one of three statuses:

- `todo`
- `in-progress`
- `done`

## Examples

Add a new task:

```bash
python task_cli.py add "Buy groceries" "Milk, eggs, and bread from the store"
```

List all tasks:

```bash
python task_cli.py list
```

List only tasks in progress:

```bash
python task_cli.py list in-progress
```

Mark a task as done:

```bash
python task_cli.py mark 1 done
```

Update a task:

```bash
python task_cli.py update 1 "Buy groceries" "Updated shopping list for the week"
```

Delete a task:

```bash
python task_cli.py delete 1
```

## Data Storage

Tasks are saved to `tasks.json` in the project root. Each task includes:

| Field | Description |
|-------|-------------|
| `id` | Unique numeric identifier |
| `task` | Short title |
| `description` | Detailed description |
| `status` | Current status (`todo`, `in-progress`, or `done`) |
| `createdAt` | ISO timestamp when the task was created |
| `updatedAt` | ISO timestamp of the last modification |

Example:

```json
[
  {
    "id": 1,
    "task": "Buy groceries",
    "description": "Milk, eggs, and bread from the store",
    "status": "todo",
    "createdAt": "2026-06-08T13:41:17.176735",
    "updatedAt": "2026-06-08T13:41:17.176735"
  }
]
```

## Project Structure

```
task-tracker-cli/
├── task_cli.py   # Main CLI application
├── task.bat      # Windows shortcut to run the CLI
├── tasks.json    # Task data (created/updated at runtime)
└── README.md
```
