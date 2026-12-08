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

def page_q3(mssg):
    html = "<h1>New Polling Unit</h1>"
    html += "<p>" + mssg + "</p>"
    
    html = html + "<form method='post' action='/new'>"
    html = html + "Name: <input name='name'><br><br>"
    html = html + "Number: <input name='number'><br><br>"
    html = html + "Ward id: <input name='ward'><br><br>"
    
    cursor.execute("SELECT lga_id, lga_name FROM lga")
    html = html + "LGA: <select name='lga'>"
    
    for lga in cursor.fetchall():
        html = html + "<option value='" + str(lga[0]) + "'>"
        html = html + str(lga[0]) + " - " + str(lga[1]) + "</option>"
    html = html + "</select><br><br>"
    
    cursor.execute("SELECT partyid, partyname FROM party")
    for party in cursor.fetchall():
        html = html + party[1] + " score: <input name='party_" + str(party[0]) + "'><br><br>"
    html = html + "<button>Submit</button>"
    return html

def save_q3(data):
    name = data['name'][0]
    number = data['number'][0]
    ward = data['ward'][0]
    lga = data['lga'][0]
    
    cursor.execute("SELECT MAX(uniqueid) FROM polling_unit")
    new_id = cursor.fetchone()[0] + 1

    cursor.execute(
        "INSERT INTO polling_unit "
        "(uniqueid, polling_unit_name, polling_unit_number, lga_id, ward_id, date_entered) "
        "VALUES (%s, %s, %s, %s, %s, NOW())",
        (new_id, name, number, lga, ward)
    )
    
    conn.commit()
    return "<p>New polling unit added successfully with ID " + str(new_id) + "</p>"