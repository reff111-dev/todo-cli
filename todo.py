import json
import os
from datetime import datetime
from rich.console import Console
from rich.table import Table

console = Console()
FILE = "todos.json"

def load_todos():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(FILE, "w") as f:
        json.dump(todos, f, indent=2)

def add_task(task):
    todos = load_todos()
    todos.append({
        "id": len(todos) + 1,
        "task": task,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_todos(todos)
    console.print(f"[green]✓ Task ditambahkan: {task}[/]")

def list_tasks():
    todos = load_todos()
    if not todos:
        console.print("[yellow]Tidak ada task.[/]")
        return
    
    table = Table(title="📋 My Todo List")
    table.add_column("ID", justify="center")
    table.add_column("Task")
    table.add_column("Status")
    table.add_column("Created")
    
    for t in todos:
        status = "[green]✓ Done[/]" if t["done"] else "[red]⏳ Pending[/]"
        table.add_row(str(t["id"]), t["task"], status, t["created"])
    
    console.print(table)

def mark_done(task_id):
    todos = load_todos()
    for t in todos:
        if t["id"] == task_id:
            t["done"] = True
            save_todos(todos)
            console.print(f"[green]Task {task_id} ditandai selesai![/]")
            return
    console.print("[red]Task tidak ditemukan.[/]")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        console.print("Usage: python todo.py [add|list|done]")
    elif sys.argv[1] == "add" and len(sys.argv) > 2:
        add_task(" ".join(sys.argv[2:]))
    elif sys.argv[1] == "list":
        list_tasks()
    elif sys.argv[1] == "done" and len(sys.argv) > 2:
        mark_done(int(sys.argv[2]))
    else:
        list_tasks()
