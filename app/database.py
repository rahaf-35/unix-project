import sqlite3

def create_database():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS synonyms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL UNIQUE,
            synonyms TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()


def insert_words():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    words = [
        ('Happy', 'Joyful, Glad, Cheerful'),
        ('Sad', 'Unhappy, Miserable'),
        ('Big', 'Large, Huge'),
        ('Small', 'Tiny, Little'),
        ('Smart', 'Clever, Intelligent'),
        ('Beautiful', 'Pretty, Lovely'),
        ('Fast', 'Quick, Rapid'),
        ('Slow', 'Sluggish, Unhurried'),
        ('Angry', 'Mad, Furious'),
        ('Easy', 'Simple, Effortless'),
        ('Difficult', 'Hard, Challenging'),
        ('Brave', 'Courageous, Fearless'),
        ('Begin', 'Start, Commence'),
        ('Help', 'Assist, Support'),
        ('Strong', 'Powerful, Mighty')
    ]

    cursor.executemany(
        'INSERT OR IGNORE INTO synonyms (word, synonyms) VALUES (?, ?)',
        words
    )

    conn.commit()
    conn.close()


if __name__ == '__main__':
    create_database()
    insert_words()
