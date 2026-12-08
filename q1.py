import pymysql
import os
from dotenv import load_dotenv
import certifi

load_dotenv(override=True)

conn = pymysql.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER2"),
    password=os.getenv("DB_PASS"),
    database=os.getenv("database"),
    port=int(os.getenv("DB_PORT", 3306)),
    ssl={"ca": certifi.where()}
)

cursor = conn.cursor()

def page_q1(unit_id):
    html = "<h1>Polling Unit Results</h1>"
    
    cursor.execute("SELECT uniqueid, polling_unit_name FROM polling_unit")
    units = cursor.fetchall()
    
    html = html + "<form method='get'>"
    html = html + "<select name='unit'>"
    
    for unit in units:
        html = html + "<option value='" + str(unit[0]) + "'>"
        html = html + str(unit[0]) + " - " + str(unit[1]) + "</option>"
        
    html = html + "</select>"
    html = html + " <button>Show</button>"
    html = html + "</form>"
    
    if unit_id != "":
        cursor.execute(
            "SELECT party_abbreviation, party_score "
            "FROM announced_pu_results "
            "WHERE polling_unit_uniqueid = %s",
            (unit_id,)
        )
        rows = cursor.fetchall()
        
        html = html + "<h2>Results for polling unit " + unit_id + "</h2>"
        
        if len(rows) == 0:
            html = html + "<p>No results found for this polling unit.</p>"
        else:
            html = html + "<table border='1'>"
            html = html + "<tr><th>Party</th><th>Score</th></tr>"
            
            for row in rows:
                html = html + "<tr><td>" + row[0] + "</td><td>" + str(row[1]) + "</td></tr>"
                
            html = html + "</table>"
            
        print("Connecting to:", os.getenv("DB_HOST"), os.getenv("database"))
            
    return html