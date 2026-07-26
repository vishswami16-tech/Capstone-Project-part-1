import sqlite3
import pandas as pd
import numpy as np
df = pd.read_csv('train.csv')
df.head()

conn = sqlite3.connect('train.db')
df.to_sql("passenger_data", conn, if_exists="replace", index=False)
cursor = conn.cursor()

def run_query(query_text, description):
    print(f"\n=== {description} ===")
    res = pd.read_sql_query(query_text, conn)
    print(res)
run_query("SELECT Name, Age, Fare FROM passenger_data WHERE Age BETWEEN 20 AND 30 LIMIT 5;",
           "1. WHERE with BETWEEN")
run_query("SELECT Pclass, AVG(Fare) as Avg_Fare FROM passenger_data GROUP BY Pclass;",
            "2. GROUP BY with AVG")
run_query("SELECT Pclass, AVG(Fare) as Avg_Fare FROM passenger_data GROUP BY Pclass HAVING Avg_Fare > 20;",
           "3. HAVING Clause")
run_query("SELECT Name, Fare FROM passenger_data ORDER BY Fare DESC LIMIT 5;",
           "4. ORDER BY with LIMIT")
run_query("SELECT Name, Age, Pclass FROM passenger_data WHERE Pclass = 1 AND (Age < 18 OR Age > 60);",
           "5. Combined WHERE with AND/OR")
run_query("SELECT Sex, COUNT(Survived) as Total_Survivors FROM passenger_data WHERE Survived = 1 GROUP BY Sex;",
           "6. COUNT grouped by Sex")
conn.close()


