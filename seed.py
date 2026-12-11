import sqlite3

conn = sqlite3.connect("catfacts.db")


cat_facts = [
    "A cat has 230 bones while a human has 206",
    "Cats sleep for about 70 percent of their lives",
    "A group of cats is called a clowder",
    "A cat cannot taste sweetness",
    "Cats use their whiskers to measure gaps",
    "A cat was once mayor of Talkeetna, Alaska",
    "Cats have five toes in front and four in back",
    "Cats were worshipped in ancient Egypt",
    "Cats, like people, tend to favor one paw over the other",
    "A cat can jump six times its own body lengt",
]



conn.execute("""
    CREATE TABLE IF NOT EXISTS facts (
        id INTEGER PRIMARY KEY,
        fact TEXT NOT NULL
    )
""")



conn.executemany(
    "INSERT INTO facts (fact) VALUES (?)",
    [[fact] for fact in cat_facts],
)


conn.commit()
conn.close()



print("🌱 Seeded db successfully...")
