from database import init_database, add_client, add_matter, reset_demo_data

def populate_demo_data():
    """Populate database with realistic Philippine legal demo data"""
    
    print("Initializing database...")
    init_database()
    
    print("Resetting any existing data...")
    reset_demo_data()
    
    print("Adding demo clients...")
    
    # Sample Clients (15 records)
    clients = [
        # Name variations for fuzzy matching demo
        ("Juan dela Cruz", "Individual", "John dela Cruz, Juan de la Cruz"),
        ("Maria Santos", "Individual", "Maria P. Santos, Mary Santos"),
        ("Roberto Santos", "Individual", "Robert Santos, Bob Santos"),
        
        # Corporate entities with variations
        ("ABC Corporation", "Corporation", "ABC Corp, ABC Inc, ABC Company"),
        ("XYZ Holdings Inc", "Corporation", "XYZ Holdings, XYZ Inc"),
        ("Manila Properties Development Corp", "Corporation", "Manila Properties, MPDC"),
        
        # Government entities
        ("Department of Public Works and Highways", "Corporation", "DPWH"),
        
        # International entities
        ("Singapore Holdings Pte Ltd", "Corporation", "Singapore Holdings, SG Holdings"),
        
        # More individuals
        ("Patricia Reyes", "Individual", "Pat Reyes, Patricia R."),
        ("Carlos Mendoza", "Individual", "Carlo Mendoza"),
        ("Ana Garcia", "Individual", "Anna Garcia, Ana G."),
        
        # Additional corporations
        ("Makati Business Solutions Inc", "Corporation", "Makati Business Solutions, MBS Inc"),
        ("Philippine Export Company", "Corporation", "Phil Export Co, PEC"),
        ("Green Energy Philippines Corp", "Corporation", "Green Energy PH, GEPC"),
        ("Tech Innovations Ltd", "Corporation", "Tech Innovations, TI Ltd"),
    ]
    
    client_ids = {}
    for idx, (name, ctype, aliases) in enumerate(clients, 1):
        client_id = add_client(name, ctype, aliases, "Active")
        client_ids[name] = client_id
        print(f"  Added client {idx}/15: {name}")
    
    print("\nAdding demo matters...")
    
    # Sample Matters (20 records) with various conflict scenarios
    matters = [
        # Property disputes
        (client_ids["ABC Corporation"], 
         "Makati CBD Lot Dispute", 
         "XYZ Holdings Inc", 
         "Property", "Active", "2024-01-15", None),
        
        (client_ids["Manila Properties Development Corp"], 
         "Land Title Dispute - BGC Property", 
         "Juan dela Cruz", 
         "Property", "Active", "2024-03-10", None),
        
        # Corporate litigation
        (client_ids["XYZ Holdings Inc"], 
         "Partnership Dissolution Case", 
         "ABC Corporation", 
         "Corporate", "Active", "2024-02-20", None),
        
        (client_ids["Tech Innovations Ltd"], 
         "Contract Breach - Software Development", 
         "Makati Business Solutions Inc", 
         "Litigation", "Active", "2024-05-01", None),
        
        # Employment cases
        (client_ids["Philippine Export Company"], 
         "Wrongful Termination Case", 
         "Maria Santos", 
         "Employment", "Active", "2024-04-15", None),
        
        (client_ids["Green Energy Philippines Corp"], 
         "Labor Dispute - Union Negotiations", 
         "Carlos Mendoza", 
         "Employment", "Closed", "2023-11-01", "2024-01-30"),
        
        # Family law
        (client_ids["Patricia Reyes"], 
         "Divorce Proceedings", 
         "Roberto Santos", 
         "Family", "Active", "2024-06-01", None),
        
        (client_ids["Ana Garcia"], 
         "Estate Settlement", 
         "Maria Santos", 
         "Family", "Active", "2024-03-20", None),
        
        # Government contracts
        (client_ids["Department of Public Works and Highways"], 
         "Public Bidding Dispute - Highway Project", 
         "Manila Properties Development Corp", 
         "Litigation", "Active", "2024-02-01", None),
        
        # More corporate cases
        (client_ids["Singapore Holdings Pte Ltd"], 
         "Investment Dispute", 
         "Philippine Export Company", 
         "Corporate", "Active", "2024-07-10", None),
        
        (client_ids["Makati Business Solutions Inc"], 
         "Trademark Infringement Case", 
         "Tech Innovations Ltd", 
         "Litigation", "Closed", "2023-08-15", "2024-02-28"),
        
        # Property cases
        (client_ids["Juan dela Cruz"], 
         "Inheritance Dispute - Family Property", 
         "Ana Garcia", 
         "Property", "Active", "2024-04-01", None),
        
        (client_ids["Roberto Santos"], 
         "Land Boundary Dispute", 
         "Patricia Reyes", 
         "Property", "Closed", "2023-10-01", "2024-03-15"),
        
        # Corporate advisory
        (client_ids["ABC Corporation"], 
         "Merger and Acquisition Advisory", 
         "", 
         "Corporate", "Active", "2024-08-01", None),
        
        (client_ids["Green Energy Philippines Corp"], 
         "Joint Venture Agreement", 
         "Singapore Holdings Pte Ltd", 
         "Corporate", "Active", "2024-05-20", None),
        
        # Employment
        (client_ids["Tech Innovations Ltd"], 
         "Executive Employment Contract Dispute", 
         "Carlos Mendoza", 
         "Employment", "Active", "2024-06-15", None),
        
        # Litigation
        (client_ids["Manila Properties Development Corp"], 
         "Construction Defect Claims", 
         "Department of Public Works and Highways", 
         "Litigation", "Active", "2024-01-25", None),
        
        (client_ids["Philippine Export Company"], 
         "International Trade Dispute", 
         "Singapore Holdings Pte Ltd", 
         "Litigation", "Closed", "2023-09-01", "2024-04-10"),
        
        # Family
        (client_ids["Maria Santos"], 
         "Child Custody Case", 
         "Roberto Santos", 
         "Family", "Active", "2024-07-01", None),
        
        # Corporate
        (client_ids["XYZ Holdings Inc"], 
         "Shareholder Rights Dispute", 
         "Juan dela Cruz", 
         "Corporate", "Active", "2024-03-30", None),
    ]
    
    for idx, matter_data in enumerate(matters, 1):
        add_matter(*matter_data)
        print(f"  Added matter {idx}/20: {matter_data[1]}")
    
    print("\n✅ Demo data population complete!")
    print(f"   - {len(clients)} clients added")
    print(f"   - {len(matters)} matters added")
    print("\n📋 Conflict Scenarios Included:")
    print("   - Direct conflicts: ABC Corp vs XYZ Holdings (multiple matters)")
    print("   - Fuzzy matches: Juan dela Cruz / John dela Cruz")
    print("   - Family relations: Maria Santos, Roberto Santos")
    print("   - Time-based: Recently closed matters")
    print("   - Clean searches: Department of Public Works (one-sided matters)")

if __name__ == "__main__":
    populate_demo_data()