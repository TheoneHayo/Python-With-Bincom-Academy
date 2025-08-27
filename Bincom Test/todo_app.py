import psycopg2
from datetime import datetime

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="bincom_todo",       
    user="postgres",
    password="Hayo24434078",  # INPUT your actual password FOR PGADMIN4!!! 
    host="localhost",
    port="5432"
)

cur = conn.cursor()

def add_task():
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")
    cur.execute("""
        INSERT INTO todo (title, description, due_date)
        VALUES (%s, %s, %s)
    """, (title, description, due_date))
    conn.commit()
    print("✅ Task added!")

def view_tasks():
    cur.execute("SELECT * FROM todo")
    rows = cur.fetchall()
    print("\n📝 Your Tasks:")
    for row in rows:
        print(row)

def update_task():
    task_id = input("Enter task ID to update: ")
    new_status = input("Enter new status (Pending/Done): ")
    cur.execute("""
        UPDATE todo SET status = %s WHERE id = %s
    """, (new_status, task_id))
    conn.commit()
    print("✅ Task updated.")

def delete_task():
    task_id = input("Enter task ID to delete: ")
    cur.execute("DELETE FROM todo WHERE id = %s", (task_id,))
    conn.commit()
    print("🗑️ Task deleted.")

def main():
    while True:
        print("\n=== TO-DO MENU ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            break
        else:
            print("Invalid option.")

    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
