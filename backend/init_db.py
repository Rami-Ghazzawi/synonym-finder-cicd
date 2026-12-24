import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), "synonyms.db")

def initialize_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL UNIQUE COLLATE NOCASE
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Synonyms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word_id INTEGER NOT NULL,
            synonym TEXT NOT NULL,
            FOREIGN KEY (word_id) REFERENCES Words(id),
            UNIQUE(word_id, synonym)
        )
    """)
    data = {
        "happy": ["glad", "joyful", "cheerful"],
        "sad": ["unhappy", "sorrowful", "miserable"],
        "beautiful": ["pretty", "gorgeous", "lovely"],
        "smart": ["clever", "intelligent", "bright"],
        "big": ["large", "huge", "enormous"],
        "small": ["little", "tiny", "miniature"],
        "fast": ["quick", "rapid", "swift"],
        "angry": ["mad", "furious", "irritated"]
    }
    for word, synonyms in data.items():
        cursor.execute(
            "INSERT OR IGNORE INTO Words (word) VALUES (?)",
            (word,)
        )
        cursor.execute(
            "SELECT id FROM Words WHERE word = ?",
            (word,)
        )
        word_id = cursor.fetchone()[0]
        for synonym in synonyms:
            cursor.execute(
                """INSERT OR IGNORE INTO Synonyms (word_id, synonym)
                   VALUES (?, ?)""",
                (word_id, synonym)
            )
    connection.commit()
    connection.close()

if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")