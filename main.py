import sys
from todo.commands import add_task, list_tasks, mark_done, remove_task

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <command> [args]")
        return

    cmd = sys.argv

    if cmd == "add":
        if len(sys.argv) < 3:
            print("Need title: python main.py add 'купить хлеб'")
            return
        add_task(sys.argv)

    elif cmd == "done":
        mark_done(int(sys.argv[2]))
    elif cmd == "remove":
        remove_task(int(sys.argv[2]))

if __name__ == "__main__":
    main()
