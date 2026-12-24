import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), "synonyms.db")


def get_synonyms(word):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT Synonyms.synonym
        FROM Words
        JOIN Synonyms ON Words.id = Synonyms.word_id
        WHERE Words.word = ? COLLATE NOCASE
    """, (word,))

    results = cursor.fetchall()
    connection.close()

    return [row[0] for row in results]