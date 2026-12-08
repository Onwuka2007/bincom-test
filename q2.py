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

def page_q2(lga_id):
    html = "<h1>Local Government Area Results</h1>"
    
    cursor.execute("SELECT lga_id, lga_name FROM lga")
    lgas = cursor.fetchall()
    
    html = html + "<form method='get'>"
    html = html + "<select name='lga'>"
    
    for lga in lgas:
        html = html + "<option value='" + str(lga[0]) + "'>"
        html = html + str(lga[0]) + " - " + str(lga[1]) + "</option>"
        
    html = html + "</select>"
    html = html + " <button>Show</button>"
    html = html + "</form>"
    
    if lga_id != "":
        cursor.execute(
            "SELECT party_abbreviation, SUM(party_score) "
            "FROM announced_pu_results "
            "JOIN polling_unit ON announced_pu_results.polling_unit_uniqueid = polling_unit.uniqueid "
            "WHERE polling_unit.lga_id = %s "
            "GROUP BY party_abbreviation",
            (lga_id,)
        )
        rows = cursor.fetchall()
        
        html = html + "<h2>Results for LGA " + lga_id + "</h2>"
        
        if len(rows) == 0:
            html = html + "<p>No results found for this LGA.</p>"
        else:
            html = html + "<table border='1'>"
            html = html + "<tr><th>Party</th><th>Total Score</th></tr>"
            
            for row in rows:
                html = html + "<tr><td>" + row[0] + "</td><td>" + str(row[1]) + "</td></tr>"
                
            html = html + "</table>"
    
    return html