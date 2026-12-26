from flask import Flask, render_template, request
import sqlite3
from datetime import date

app = Flask(__name__)


def search_word(word):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        'SELECT synonyms FROM synonyms WHERE word = ? COLLATE NOCASE',
        (word,)
    )

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


def get_word_of_day():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT word, synonyms FROM synonyms ORDER BY word')
    words = cursor.fetchall()
    conn.close()

    if not words:
        return None

    index = date.today().toordinal() % len(words)
    return words[index]


@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    message = None

    if request.method == 'POST':
        word = request.form['word'].strip()

        if word:
            result = search_word(word)

            if result is None:
                message = 'Word not found in our dictionary.'

        else:
            message = 'Please enter a word.'

    return render_template(
        'index.html',
        result=result,
        message=message,
        word_of_day=get_word_of_day()
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
