from fuzzywuzzy import fuzz
from database import get_all_clients, get_all_matters, get_all_client_names, get_all_opposing_parties
from datetime import datetime

# Similarity thresholds
ABSOLUTE_CONFLICT_THRESHOLD = 90  # 90%+ match = absolute conflict
POTENTIAL_CONFLICT_THRESHOLD = 70  # 70-89% match = potential conflict

class ConflictResult:
    """Class to store conflict check results"""
    def __init__(self, search_name):
        self.search_name = search_name
        self.absolute_conflicts = []
        self.potential_conflicts = []
        self.no_conflicts = []
        self.search_timestamp = datetime.now()
    
    def get_severity(self):
        """Determine overall conflict severity"""
        if self.absolute_conflicts:
            return "ABSOLUTE CONFLICT"
        elif self.potential_conflicts:
            return "POTENTIAL CONFLICT"
        else:
            return "NO CONFLICT FOUND"
    
    def get_recommendation(self):
        """Get recommendation based on conflicts found"""
        if self.absolute_conflicts:
            return "⛔ DO NOT PROCEED - Seek senior partner approval and conflict waiver"
        elif self.potential_conflicts:
            return "⚠️  REVIEW REQUIRED - Investigate potential conflicts before proceeding"
        else:
            return "✅ CLEAR TO PROCEED - No conflicts detected"
    
    def add_absolute_conflict(self, match_type, matched_name, similarity, details):
        """Add an absolute conflict"""
        self.absolute_conflicts.append({
            'type': match_type,
            'matched_name': matched_name,
            'similarity': similarity,
            'details': details
        })
    
    def add_potential_conflict(self, match_type, matched_name, similarity, details):
        """Add a potential conflict"""
        self.potential_conflicts.append({
            'type': match_type,
            'matched_name': matched_name,
            'similarity': similarity,
            'details': details
        })

def fuzzy_match_score(name1, name2):
    """
    Calculate fuzzy match score between two names
    Uses token_sort_ratio for better handling of word order variations
    """
    if not name1 or not name2:
        return 0
    
    # Normalize names (lowercase, strip whitespace)
    name1 = name1.lower().strip()
    name2 = name2.lower().strip()
    
    # Use token_sort_ratio - handles word order variations
    # Example: "Juan dela Cruz" vs "dela Cruz, Juan" = high score
    score = fuzz.token_sort_ratio(name1, name2)
    
    return score

def check_name_similarity(search_name, target_name):
    """
    Check if two names match above threshold
    Returns: (is_match, similarity_score, match_level)
    """
    score = fuzzy_match_score(search_name, target_name)
    
    if score >= ABSOLUTE_CONFLICT_THRESHOLD:
        return (True, score, "ABSOLUTE")
    elif score >= POTENTIAL_CONFLICT_THRESHOLD:
        return (True, score, "POTENTIAL")
    else:
        return (False, score, "NONE")

def check_against_clients(search_name):
    """
    Check search name against all clients and their aliases
    Returns list of matches with details
    """
    matches = []
    clients = get_all_client_names()
    
    for client in clients:
        client_id, client_name, aliases = client
        
        # Check main client name
        is_match, score, level = check_name_similarity(search_name, client_name)
        if is_match:
            matches.append({
                'client_id': client_id,
                'matched_name': client_name,
                'match_type': 'Client Name',
                'similarity': score,
                'level': level
            })
        
        # Check aliases
        if aliases:
            alias_list = [a.strip() for a in aliases.split(',')]
            for alias in alias_list:
                is_match, score, level = check_name_similarity(search_name, alias)
                if is_match:
                    matches.append({
                        'client_id': client_id,
                        'matched_name': alias,
                        'match_type': f'Client Alias (Main: {client_name})',
                        'similarity': score,
                        'level': level
                    })
    
    return matches

def check_against_opposing_parties(search_name):
    """
    Check search name against all opposing parties in matters
    Returns list of matches with details
    """
    matches = []
    opposing_parties = get_all_opposing_parties()
    
    for party in opposing_parties:
        opposing_party, matter_id, matter_title, status = party
        
        is_match, score, level = check_name_similarity(search_name, opposing_party)
        if is_match:
            matches.append({
                'matter_id': matter_id,
                'matched_name': opposing_party,
                'match_type': 'Opposing Party',
                'matter_title': matter_title,
                'matter_status': status,
                'similarity': score,
                'level': level
            })
    
    return matches

def get_client_details(client_id):
    """Get detailed client information including all matters"""
    from database import get_client_by_id, get_client_matters
    
    client = get_client_by_id(client_id)
    if not client:
        return None
    
    matters = get_client_matters(client_id)
    
    return {
        'client_id': client[0],
        'client_name': client[1],
        'client_type': client[2],
        'aliases': client[3],
        'status': client[4],
        'date_added': client[5],
        'matters': matters
    }

def perform_conflict_check(search_name, include_details=True):
    """
    Main conflict checking function
    Checks against both clients and opposing parties
    Returns ConflictResult object
    
    Args:
        search_name: Name to check for conflicts
        include_details: If True, includes full client/matter details
    """
    result = ConflictResult(search_name)
    
    # Track matched client IDs to avoid duplicate reporting
    matched_client_ids = set()
    
    # Check against existing clients
    client_matches = check_against_clients(search_name)
    for match in client_matches:
        client_id = match['client_id']
        
        # Get additional details if requested
        extra_details = ""
        if include_details and client_id not in matched_client_ids:
            client_info = get_client_details(client_id)
            if client_info:
                active_matters = [m for m in client_info['matters'] if m[5] == 'Active']
                extra_details = f" | Active Matters: {len(active_matters)}"
        
        matched_client_ids.add(client_id)
        details = f"Client ID: {match['client_id']} | Match Type: {match['match_type']}{extra_details}"
        
        if match['level'] == 'ABSOLUTE':
            result.add_absolute_conflict(
                'Existing Client',
                match['matched_name'],
                match['similarity'],
                details
            )
        else:  # POTENTIAL
            result.add_potential_conflict(
                'Existing Client',
                match['matched_name'],
                match['similarity'],
                details
            )
    
    # Check against opposing parties
    opposing_matches = check_against_opposing_parties(search_name)
    for match in opposing_matches:
        details = f"Matter: {match['matter_title']} | Status: {match['matter_status']} | Matter ID: {match['matter_id']}"
        
        if match['level'] == 'ABSOLUTE':
            result.add_absolute_conflict(
                'Opposing Party in Existing Matter',
                match['matched_name'],
                match['similarity'],
                details
            )
        else:  # POTENTIAL
            result.add_potential_conflict(
                'Opposing Party in Existing Matter',
                match['matched_name'],
                match['similarity'],
                details
            )
    
    return result

def quick_conflict_check(search_name):
    """
    Quick conflict check - returns simple True/False
    Useful for batch processing or quick validation
    """
    result = perform_conflict_check(search_name, include_details=False)
    return len(result.absolute_conflicts) > 0 or len(result.potential_conflicts) > 0

def get_conflict_summary(search_name):
    """
    Get a summary dict of conflict check results
    Useful for API responses or UI display
    """
    result = perform_conflict_check(search_name)
    
    return {
        'search_name': result.search_name,
        'severity': result.get_severity(),
        'recommendation': result.get_recommendation(),
        'absolute_count': len(result.absolute_conflicts),
        'potential_count': len(result.potential_conflicts),
        'timestamp': result.search_timestamp.strftime('%Y-%m-%d %H:%M:%S')
    }

def print_conflict_report(result):
    """Print a formatted conflict check report"""
    print("\n" + "=" * 70)
    print("CONFLICT OF INTEREST CHECK REPORT")
    print("=" * 70)
    print(f"Search Name: {result.search_name}")
    print(f"Check Date: {result.search_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\nSEVERITY: {result.get_severity()}")
    print("-" * 70)
    
    if result.absolute_conflicts:
        print(f"\n🔴 ABSOLUTE CONFLICTS ({len(result.absolute_conflicts)}):")
        for i, conflict in enumerate(result.absolute_conflicts, 1):
            print(f"\n  {i}. Matched Name: {conflict['matched_name']}")
            print(f"     Similarity: {conflict['similarity']}%")
            print(f"     Type: {conflict['type']}")
            print(f"     Details: {conflict['details']}")
    
    if result.potential_conflicts:
        print(f"\n🟡 POTENTIAL CONFLICTS ({len(result.potential_conflicts)}):")
        for i, conflict in enumerate(result.potential_conflicts, 1):
            print(f"\n  {i}. Matched Name: {conflict['matched_name']}")
            print(f"     Similarity: {conflict['similarity']}%")
            print(f"     Type: {conflict['type']}")
            print(f"     Details: {conflict['details']}")
    
    if not result.absolute_conflicts and not result.potential_conflicts:
        print("\n✅ NO CONFLICTS FOUND")
        print("   The searched name does not match any existing clients or opposing parties.")
    
    print("\n" + "-" * 70)
    print(f"RECOMMENDATION:\n{result.get_recommendation()}")
    print("=" * 70 + "\n")

def generate_report_text(result):
    """Generate a text-based conflict report"""
    lines = []
    lines.append("=" * 70)
    lines.append("CONFLICT OF INTEREST CHECK REPORT")
    lines.append("=" * 70)
    lines.append(f"Search Name: {result.search_name}")
    lines.append(f"Check Date: {result.search_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"\nSEVERITY: {result.get_severity()}")
    lines.append("-" * 70)
    
    if result.absolute_conflicts:
        lines.append(f"\n🔴 ABSOLUTE CONFLICTS ({len(result.absolute_conflicts)}):")
        for i, conflict in enumerate(result.absolute_conflicts, 1):
            lines.append(f"\n  {i}. Matched Name: {conflict['matched_name']}")
            lines.append(f"     Similarity: {conflict['similarity']}%")
            lines.append(f"     Type: {conflict['type']}")
            lines.append(f"     Details: {conflict['details']}")
    
    if result.potential_conflicts:
        lines.append(f"\n🟡 POTENTIAL CONFLICTS ({len(result.potential_conflicts)}):")
        for i, conflict in enumerate(result.potential_conflicts, 1):
            lines.append(f"\n  {i}. Matched Name: {conflict['matched_name']}")
            lines.append(f"     Similarity: {conflict['similarity']}%")
            lines.append(f"     Type: {conflict['type']}")
            lines.append(f"     Details: {conflict['details']}")
    
    if not result.absolute_conflicts and not result.potential_conflicts:
        lines.append("\n✅ NO CONFLICTS FOUND")
        lines.append("   The searched name does not match any existing clients or opposing parties.")
    
    lines.append("\n" + "-" * 70)
    lines.append(f"RECOMMENDATION:\n{result.get_recommendation()}")
    lines.append("=" * 70)
    
    return "\n".join(lines)

def export_report(result, filename=None):
    """
    Export conflict report to a text file
    
    Args:
        result: ConflictResult object
        filename: Optional custom filename (default: auto-generated)
    
    Returns:
        filename: The name of the saved file
    """
    if filename is None:
        # Auto-generate filename with timestamp
        timestamp = result.search_timestamp.strftime('%Y%m%d_%H%M%S')
        safe_name = result.search_name.replace(' ', '_').replace('/', '_')
        filename = f"conflict_report_{safe_name}_{timestamp}.txt"
    
    report_text = generate_report_text(result)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    return filename

def batch_conflict_check(names_list):
    """
    Perform conflict checks on multiple names
    
    Args:
        names_list: List of names to check
    
    Returns:
        List of ConflictResult objects
    """
    results = []
    for name in names_list:
        result = perform_conflict_check(name)
        results.append(result)
    return results

def generate_batch_summary(results):
    """Generate summary report for batch conflict checks"""
    lines = []
    lines.append("=" * 70)
    lines.append("BATCH CONFLICT CHECK SUMMARY")
    lines.append("=" * 70)
    lines.append(f"Total Checks: {len(results)}")
    lines.append(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("-" * 70)
    
    absolute_count = sum(1 for r in results if r.absolute_conflicts)
    potential_count = sum(1 for r in results if r.potential_conflicts and not r.absolute_conflicts)
    clear_count = sum(1 for r in results if not r.absolute_conflicts and not r.potential_conflicts)
    
    lines.append(f"\nSummary:")
    lines.append(f"  🔴 Absolute Conflicts: {absolute_count}")
    lines.append(f"  🟡 Potential Conflicts: {potential_count}")
    lines.append(f"  ✅ Clear: {clear_count}")
    lines.append("\n" + "-" * 70)
    
    for i, result in enumerate(results, 1):
        lines.append(f"\n{i}. {result.search_name}")
        lines.append(f"   Severity: {result.get_severity()}")
        if result.absolute_conflicts:
            lines.append(f"   Absolute: {len(result.absolute_conflicts)} match(es)")
        if result.potential_conflicts:
            lines.append(f"   Potential: {len(result.potential_conflicts)} match(es)")
    
    lines.append("\n" + "=" * 70)
    return "\n".join(lines)

# Test function
if __name__ == "__main__":
    print("CONFLICT CHECKER - TEST MODE\n")
    
    # Test cases
    test_cases = [
        "John dela Cruz",          # Should match Juan dela Cruz (fuzzy)
        "ABC Corp",                # Should match ABC Corporation (alias)
        "Maria Santos",            # Should match as client AND opposing party
        "New Client Name",         # Should have no conflicts
        "XYZ Holdings",            # Should match XYZ Holdings Inc
    ]
    
    for test_name in test_cases:
        print(f"\n{'='*70}")
        print(f"Testing: {test_name}")
        print('='*70)
        result = perform_conflict_check(test_name)
        print_conflict_report(result)
        input("Press Enter to continue to next test...")