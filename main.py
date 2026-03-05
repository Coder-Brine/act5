import sqlite3

db = 'database.sqlite'
print('Opened data successfully')

import pandas as pd
table = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table'; """, conn)

print(table)

matches = pd.read_sql("""SELECT * 
                      FROM Match; """,conn)
                      
print(matches.info())