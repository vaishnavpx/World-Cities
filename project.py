import sqlite3
import pandas as pd

conn=sqlite3.connect("cities.db")

conn.execute("DROP TABLE IF EXISTS CITY;")

conn.execute("""
CREATE TABLE CITY (
CITY_ID INTEGER PRIMARY KEY,
CITY_NAME TEXT NOT NULL UNIQUE,
COUNTRY TEXT NOT NULL,
POPULATION INTEGER,
IS_CAPITAL TEXT DEFAULT 'NO'
);
""")
conn.commit()
print("Table created successfully!")

conn.execute("INSERT INTO CITY VALUES (1,"TOKYO","JAPAN",13960000,"YES");")
conn.execute("INSERT INTO CITY VALUES (2,"NAIROBI","KENYA",4397000,"YES");")
conn.execute("INSERT INTO CITY VALUES (3,"MUMBAI","INDIA",20667656,"NO");")
conn.execute("INSERT INTO CITY VALUES (4,"SAO PAULO","BRAZIL",12325232,"NO");")
conn.execute("INSERT INTO CITY VALUES (5,"LONDON","UK",9541000,"YES");")
conn.execute("INSERT INTO CITY VALUES (CITY_ID,CITY_NAME,COUNTRY) VALUES (6,"SYDNEY","AUSTRALIA");")

conn.commit()
print("Rows inserted successfully!")

cities=pd.read_sql("SELECT * FROM CITY",conn)
print(cities)

print("\n----TESTING PRIMARY KEY----")
try:
    conn.execute("INSERT INTO CITY VALUES (1,"CARIO","EGYPT",21323000,"YES");")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected",e)
    print("CITY_ID 1 already belongs to tokyo -- PRIMARY KEY should be unique.")

print("\n----TESTING NOT NULL----")
try:
    conn.execute("INSERT INTO CITY VALUES (7,"BERLIN","NULL",3645000,"YES");")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected",e)
    print("COUNTRY is NOT NULL -- every row must provide a COUNTRY.")




conn.close()