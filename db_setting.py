import sqlite3


conn = sqlite3.connect('datafile.db')
cursor = conn.cursor()

cursor.execute(
    """CREATE TABLE cash (transaction_id INTEGER PRIMARY KEY, taiwanese_dollar INTEGER, US_dollar REAL, note VARCHAR(30), date_info DATE)""")

cursor.execute(
    """CREATE TABLE stock (transaction_id INTEGER PRIMARY KEY, stock_id VARCHAR(10), stock_num INTEGER, stock_price REAL, processing_fee, tax INTEGER, date_info DATE)""")

conn.commit()
conn.close()
