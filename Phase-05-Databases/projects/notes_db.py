import sqlite3

def init_db():
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_note(title, content):
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (title, content) VALUES (?, ?)", (title, content))
    conn.commit()
    conn.close()
    print("✅ Note saved to database!")

def view_notes():
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()
    conn.close()
    
    print("\n--- 📓 Your Saved Notes ---")
    for note in notes:
        print(f"ID: {note[0]} | Title: {note[1]}")
        print(f"Content: {note[2]}\n")

def main():
    init_db()
    while True:
        print("\n--- 🗒️ SQLite Notes App ---")
        print("1. View Notes")
        print("2. Add Note")
        print("3. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            view_notes()
        elif choice == '2':
            t = input("Enter Title: ")
            c = input("Enter Content: ")
            add_note(t, c)
        elif choice == '3':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
