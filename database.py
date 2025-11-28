import sqlite3
from datetime import datetime

DB_NAME = "conflict_check.db"

def init_database():
    """Initialize the database with clients and matters tables"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create clients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            client_id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_name TEXT NOT NULL,
            client_type TEXT CHECK(client_type IN ('Individual', 'Corporation')),
            aliases TEXT,
            status TEXT CHECK(status IN ('Active', 'Inactive')) DEFAULT 'Active',
            date_added DATE DEFAULT CURRENT_DATE
        )
    ''')
    
    # Create matters table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS matters (
            matter_id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER NOT NULL,
            matter_title TEXT NOT NULL,
            opposing_party TEXT,
            matter_type TEXT CHECK(matter_type IN ('Litigation', 'Corporate', 'Property', 'Family', 'Employment')),
            status TEXT CHECK(status IN ('Active', 'Closed')) DEFAULT 'Active',
            date_opened DATE,
            date_closed DATE,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

def add_client(client_name, client_type, aliases="", status="Active"):
    """Add a new client to the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO clients (client_name, client_type, aliases, status)
        VALUES (?, ?, ?, ?)
    ''', (client_name, client_type, aliases, status))
    
    conn.commit()
    client_id = cursor.lastrowid
    conn.close()
    return client_id

def add_matter(client_id, matter_title, opposing_party="", matter_type="Litigation", 
               status="Active", date_opened=None, date_closed=None):
    """Add a new matter to the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    if date_opened is None:
        date_opened = datetime.now().strftime('%Y-%m-%d')
    
    cursor.execute('''
        INSERT INTO matters (client_id, matter_title, opposing_party, matter_type, 
                           status, date_opened, date_closed)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (client_id, matter_title, opposing_party, matter_type, status, date_opened, date_closed))
    
    conn.commit()
    matter_id = cursor.lastrowid
    conn.close()
    return matter_id

def get_all_clients():
    """Retrieve all clients from the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM clients')
    clients = cursor.fetchall()
    
    conn.close()
    return clients

def get_all_matters():
    """Retrieve all matters from the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM matters')
    matters = cursor.fetchall()
    
    conn.close()
    return matters

def get_client_matters(client_id):
    """Get all matters for a specific client"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM matters WHERE client_id = ?', (client_id,))
    matters = cursor.fetchall()
    
    conn.close()
    return matters

def get_client_by_id(client_id):
    """Get a specific client by ID"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM clients WHERE client_id = ?', (client_id,))
    client = cursor.fetchone()
    
    conn.close()
    return client

def get_matter_by_id(matter_id):
    """Get a specific matter by ID"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM matters WHERE matter_id = ?', (matter_id,))
    matter = cursor.fetchone()
    
    conn.close()
    return matter

def search_clients_by_name(search_term):
    """Search clients by name (partial match)"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    search_pattern = f"%{search_term}%"
    cursor.execute('''
        SELECT * FROM clients 
        WHERE client_name LIKE ? OR aliases LIKE ?
    ''', (search_pattern, search_pattern))
    
    clients = cursor.fetchall()
    conn.close()
    return clients

def get_all_client_names():
    """Get all client names and aliases for conflict checking"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT client_id, client_name, aliases FROM clients')
    clients = cursor.fetchall()
    
    conn.close()
    return clients

def get_all_opposing_parties():
    """Get all unique opposing parties from matters"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT DISTINCT opposing_party, matter_id, matter_title, status 
        FROM matters 
        WHERE opposing_party != ""
    ''')
    
    parties = cursor.fetchall()
    conn.close()
    return parties

def get_matters_with_client_info():
    """Get all matters joined with client information"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            m.matter_id,
            m.matter_title,
            c.client_name,
            m.opposing_party,
            m.matter_type,
            m.status,
            m.date_opened,
            m.date_closed
        FROM matters m
        JOIN clients c ON m.client_id = c.client_id
        ORDER BY m.date_opened DESC
    ''')
    
    matters = cursor.fetchall()
    conn.close()
    return matters

def update_client(client_id, client_name=None, client_type=None, aliases=None, status=None):
    """Update an existing client"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Build dynamic update query
    updates = []
    params = []
    
    if client_name is not None:
        updates.append("client_name = ?")
        params.append(client_name)
    if client_type is not None:
        updates.append("client_type = ?")
        params.append(client_type)
    if aliases is not None:
        updates.append("aliases = ?")
        params.append(aliases)
    if status is not None:
        updates.append("status = ?")
        params.append(status)
    
    if updates:
        params.append(client_id)
        query = f"UPDATE clients SET {', '.join(updates)} WHERE client_id = ?"
        cursor.execute(query, params)
        conn.commit()
    
    conn.close()

def update_matter(matter_id, matter_title=None, opposing_party=None, matter_type=None, 
                 status=None, date_opened=None, date_closed=None):
    """Update an existing matter"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Build dynamic update query
    updates = []
    params = []
    
    if matter_title is not None:
        updates.append("matter_title = ?")
        params.append(matter_title)
    if opposing_party is not None:
        updates.append("opposing_party = ?")
        params.append(opposing_party)
    if matter_type is not None:
        updates.append("matter_type = ?")
        params.append(matter_type)
    if status is not None:
        updates.append("status = ?")
        params.append(status)
    if date_opened is not None:
        updates.append("date_opened = ?")
        params.append(date_opened)
    if date_closed is not None:
        updates.append("date_closed = ?")
        params.append(date_closed)
    
    if updates:
        params.append(matter_id)
        query = f"UPDATE matters SET {', '.join(updates)} WHERE matter_id = ?"
        cursor.execute(query, params)
        conn.commit()
    
    conn.close()

def delete_client(client_id):
    """Delete a client and all associated matters"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Delete associated matters first
    cursor.execute('DELETE FROM matters WHERE client_id = ?', (client_id,))
    # Delete client
    cursor.execute('DELETE FROM clients WHERE client_id = ?', (client_id,))
    
    conn.commit()
    conn.close()

def delete_matter(matter_id):
    """Delete a specific matter"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM matters WHERE matter_id = ?', (matter_id,))
    
    conn.commit()
    conn.close()

def get_database_stats():
    """Get summary statistics of the database"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Count clients
    cursor.execute('SELECT COUNT(*) FROM clients')
    total_clients = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM clients WHERE status = "Active"')
    active_clients = cursor.fetchone()[0]
    
    # Count matters
    cursor.execute('SELECT COUNT(*) FROM matters')
    total_matters = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM matters WHERE status = "Active"')
    active_matters = cursor.fetchone()[0]
    
    conn.close()
    
    return {
        'total_clients': total_clients,
        'active_clients': active_clients,
        'total_matters': total_matters,
        'active_matters': active_matters
    }

def reset_demo_data():
    """Clear all data from the database (for demo reset)"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM matters')
    cursor.execute('DELETE FROM clients')
    cursor.execute('DELETE FROM sqlite_sequence')  # Reset auto-increment
    
    conn.commit()
    conn.close()
    print("✅ Demo data reset successfully!")

if __name__ == "__main__":
    # Test the database creation
    init_database()
    print("Database schema created successfully!")
    print(f"Database file: {DB_NAME}")