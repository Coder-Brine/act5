import sqlite3

db = 'database.sqlite'

conn - sqlite3.connect(db)
print('Opened Successlly')

import pandas as pd
tables = pd.read_sql("""SELECT * 
                     FROM sqlite_master
                     WHERE type='table'; """, conn)
                    
print(tables)

teams = pd.read_sql("""SELECT * 
                    FROM Team; """, conn)
                    
print(tables)

matches = pd.read_sql("""SELECT * 
                      FROM Match;""", conn)

print(matches)

MI_wins = pd.read_sql("""SELECT *
                      FROM Match
                      WHERE Match_Winner == 7; """, conn)
                      
MI_S8_S9 = pd.read_sql(""" SELECT * 
                       FROM Match
                       WHERE Match_Winner == 7 and Season_Id IN (8,9);""", conn)

print(MI_S8_S9)

min_max_margin = pd.read_sql("""SELECT MIN(Win_Margin),Max(Win_Margin)
                            FROM Match; """, conn)


print(min_max_margin)
