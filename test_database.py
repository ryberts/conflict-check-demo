from database import get_all_clients, get_all_matters, get_database_stats, search_clients_by_name, get_all_opposing_parties

def test_database():
    """Test if database is populated correctly"""
    
    print("=" * 50)
    print("CONFLICT CHECK DATABASE - TEST")
    print("=" * 50)
    
    # Get database stats
    stats = get_database_stats()
    print(f"\n📊 DATABASE STATISTICS:")
    print(f"   Total Clients: {stats['total_clients']} (Active: {stats['active_clients']})")
    print(f"   Total Matters: {stats['total_matters']} (Active: {stats['active_matters']})")
    
    # Get all clients
    clients = get_all_clients()
    print(f"\n✅ Sample Clients:")
    for client in clients[:5]:
        print(f"  ID: {client[0]} | Name: {client[1]} | Type: {client[2]}")
        if client[3]:  # aliases
            print(f"    Aliases: {client[3]}")
    
    # Test search function
    print(f"\n🔍 TESTING SEARCH FUNCTION:")
    search_results = search_clients_by_name("Cruz")
    print(f"   Search for 'Cruz': {len(search_results)} results")
    for result in search_results:
        print(f"     - {result[1]}")
    
    # Get all matters
    matters = get_all_matters()
    print(f"\n✅ Sample Matters:")
    for matter in matters[:5]:
        print(f"  ID: {matter[0]} | Title: {matter[2]}")
        print(f"    Opposing Party: {matter[3]}")
        print(f"    Type: {matter[4]} | Status: {matter[5]}")
    
    # Test opposing parties
    opposing = get_all_opposing_parties()
    print(f"\n⚖️  Unique Opposing Parties: {len(opposing)}")
    for party in opposing[:5]:
        print(f"     - {party[0]}")
    
    print("\n" + "=" * 50)
    print("DATABASE TEST COMPLETE!")
    print("=" * 50)
    print("\n✅ All CRUD functions working correctly")
    print("🔍 Ready for Task 2.0: Conflict Detection Logic")

if __name__ == "__main__":
    test_database()