from db_config import get_connection

def add_police(name, rank, contact):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO POLICE (officer_name, officer_rank, contact_no) VALUES (%s, %s, %s)", (name, rank, contact))
    conn.commit()
    print("Officer added!")
    conn.close()

def view_police():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM POLICE")
    for row in cursor.fetchall():
        print(row)
    conn.close()

def add_case(status, date_op, date_closed, officer_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO CASE_TABLE (status, date_op, date_closed, officer_id) VALUES (%s, %s, %s, %s)", (status, date_op, date_closed, officer_id))
    conn.commit()
    print("Case added!")
    conn.close()

def view_cases():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM CASE_TABLE")
    for row in cursor.fetchall():
        print(row)
    conn.close()

def add_criminal(name, age, gender, address):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO CRIMINAL (criminal_name, age, gender, address) VALUES (%s, %s, %s, %s)", (name, age, gender, address))
    conn.commit()
    print("Criminal added!")
    conn.close()

def view_criminals():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM CRIMINAL")
    for row in cursor.fetchall():
        print(row)
    conn.close()

def add_crime(time, date, type, case_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO CRIME_TABLE (time, date, type, case_id) VALUES (%s, %s, %s, %s)", (time, date, type, case_id))
    conn.commit()
    print("Crime added!")
    conn.close()

def add_evidence(type, description, collected_date, case_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO EVIDENCE (type, description, collected_date, case_id) VALUES (%s, %s, %s, %s)", (type, description, collected_date, case_id))
    conn.commit()
    print("Evidence added!")
    conn.close()

def full_case_report(case_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.case_id, c.status, c.date_op,
               p.officer_name, cr.type, e.type, e.description
        FROM CASE_TABLE c
        JOIN POLICE p ON c.officer_id = p.officer_id
        LEFT JOIN CRIME_TABLE cr ON cr.case_id = c.case_id
        LEFT JOIN EVIDENCE e ON e.case_id = c.case_id
        WHERE c.case_id = %s
    """, (case_id,))
    for row in cursor.fetchall():
        print(row)
    conn.close()

if __name__ == "__main__":
    while True:
        print("\n=== POLICE DBMS ===")
        print("1. Add Police Officer")
        print("2. View All Officers")
        print("3. Add Case")
        print("4. View All Cases")
        print("5. Add Criminal")
        print("6. View All Criminals")
        print("7. Add Crime")
        print("8. Add Evidence")
        print("9. View Full Case Report")
        print("0. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            n = input("Name: ")
            r = input("Rank: ")
            c = input("Contact No: ")
            add_police(n, r, c)
        elif choice == "2":
            view_police()
        elif choice == "3":
            s = input("Status (open/closed): ")
            d1 = input("Date Opened (YYYY-MM-DD): ")
            d2 = input("Date Closed (YYYY-MM-DD or None): ")
            oid = int(input("Officer ID: "))
            add_case(s, d1, d2, oid)
        elif choice == "4":
            view_cases()
        elif choice == "5":
            n = input("Name: ")
            a = int(input("Age: "))
            g = input("Gender: ")
            addr = input("Address: ")
            add_criminal(n, a, g, addr)
        elif choice == "6":
            view_criminals()
        elif choice == "7":
            t = input("Time (HH:MM:SS): ")
            d = input("Date (YYYY-MM-DD): ")
            tp = input("Crime Type: ")
            cid = int(input("Case ID: "))
            add_crime(t, d, tp, cid)
        elif choice == "8":
            t = input("Evidence Type: ")
            desc = input("Description: ")
            cd = input("Collected Date (YYYY-MM-DD): ")
            cid = int(input("Case ID: "))
            add_evidence(t, desc, cd, cid)
        elif choice == "9":
            cid = int(input("Case ID: "))
            full_case_report(cid)
        elif choice == "0":
            print("Goodbye!")
            break