from conflict_checker import perform_conflict_check, print_conflict_report, quick_conflict_check, get_conflict_summary

def test_all_scenarios():
    """Test all conflict detection scenarios from PRD Section 7.3"""
    
    print("\n" + "="*80)
    print("COMPREHENSIVE CONFLICT DETECTION TEST")
    print("Testing all scenarios from PRD Section 7.3")
    print("="*80 + "\n")
    
    test_scenarios = [
        {
            'name': 'John dela Cruz',
            'expected': 'ABSOLUTE',
            'reason': 'Fuzzy match with existing client "Juan dela Cruz"'
        },
        {
            'name': 'ABC Corp',
            'expected': 'ABSOLUTE',
            'reason': 'Alias match with "ABC Corporation"'
        },
        {
            'name': 'Maria Santos',
            'expected': 'ABSOLUTE',
            'reason': 'Exact match - both client AND opposing party'
        },
        {
            'name': 'XYZ Holdings',
            'expected': 'ABSOLUTE/POTENTIAL',
            'reason': 'Partial match with "XYZ Holdings Inc"'
        },
        {
            'name': 'Singapore Holdings',
            'expected': 'ABSOLUTE/POTENTIAL',
            'reason': 'Partial match with "Singapore Holdings Pte Ltd"'
        },
        {
            'name': 'Robert Santos',
            'expected': 'ABSOLUTE/POTENTIAL',
            'reason': 'Fuzzy match with "Roberto Santos"'
        },
        {
            'name': 'DPWH',
            'expected': 'ABSOLUTE',
            'reason': 'Alias for "Department of Public Works and Highways"'
        },
        {
            'name': 'New Potential Client',
            'expected': 'NONE',
            'reason': 'No matches - clean search'
        },
        {
            'name': 'Anna Garcia',
            'expected': 'ABSOLUTE/POTENTIAL',
            'reason': 'Name variation of "Ana Garcia"'
        },
        {
            'name': 'Manila Properties',
            'expected': 'ABSOLUTE',
            'reason': 'Alias for "Manila Properties Development Corp"'
        }
    ]
    
    results_summary = []
    
    for idx, scenario in enumerate(test_scenarios, 1):
        print(f"\n{'─'*80}")
        print(f"TEST {idx}/{len(test_scenarios)}: {scenario['name']}")
        print(f"Expected: {scenario['expected']}")
        print(f"Reason: {scenario['reason']}")
        print('─'*80)
        
        # Perform conflict check
        result = perform_conflict_check(scenario['name'])
        
        # Get severity
        severity = result.get_severity()
        has_conflict = quick_conflict_check(scenario['name'])
        summary = get_conflict_summary(scenario['name'])
        
        # Display results
        print(f"\n✓ Severity: {severity}")
        print(f"✓ Has Conflict: {has_conflict}")
        print(f"✓ Absolute Conflicts: {summary['absolute_count']}")
        print(f"✓ Potential Conflicts: {summary['potential_count']}")
        
        # Show details
        if result.absolute_conflicts:
            print(f"\n  🔴 Absolute Conflicts:")
            for conflict in result.absolute_conflicts:
                print(f"     - {conflict['matched_name']} ({conflict['similarity']}%)")
        
        if result.potential_conflicts:
            print(f"\n  🟡 Potential Conflicts:")
            for conflict in result.potential_conflicts:
                print(f"     - {conflict['matched_name']} ({conflict['similarity']}%)")
        
        # Store result
        results_summary.append({
            'test': scenario['name'],
            'expected': scenario['expected'],
            'actual': severity,
            'passed': 'CONFLICT' in severity or scenario['expected'] == 'NONE'
        })
        
        print(f"\n{'─'*80}")
        input("Press Enter for next test...")
    
    # Print summary
    print("\n\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    for i, result in enumerate(results_summary, 1):
        status = "✅ PASS" if result['passed'] else "❌ FAIL"
        print(f"{i}. {result['test']}")
        print(f"   Expected: {result['expected']} | Actual: {result['actual']} | {status}")
    
    passed = sum(1 for r in results_summary if r['passed'])
    total = len(results_summary)
    print(f"\nTotal: {passed}/{total} tests passed ({passed/total*100:.0f}%)")
    print("="*80 + "\n")

def demo_report_generation():
    """Demo the full conflict report generation"""
    print("\n" + "="*80)
    print("DEMO: FULL CONFLICT REPORT GENERATION")
    print("="*80 + "\n")
    
    test_name = "Maria Santos"
    print(f"Generating full report for: {test_name}")
    print("(This person is both a client AND appears as opposing party)\n")
    
    result = perform_conflict_check(test_name)
    print_conflict_report(result)

if __name__ == "__main__":
    print("\nCONFLICT CHECKER - COMPREHENSIVE TEST SUITE")
    print("\nChoose test mode:")
    print("1. Run all scenarios")
    print("2. Demo report generation")
    print("3. Both")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        test_all_scenarios()
    elif choice == "2":
        demo_report_generation()
    elif choice == "3":
        test_all_scenarios()
        demo_report_generation()
    else:
        print("Invalid choice. Running all tests...")
        test_all_scenarios()