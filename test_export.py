from conflict_checker import perform_conflict_check, export_report, batch_conflict_check, generate_batch_summary
import os

def test_single_export():
    """Test exporting a single conflict report"""
    print("\n" + "="*70)
    print("TEST: Single Report Export")
    print("="*70)
    
    # Perform conflict check
    search_name = "Maria Santos"
    print(f"\nChecking conflicts for: {search_name}")
    result = perform_conflict_check(search_name)
    
    # Export report
    filename = export_report(result)
    print(f"\n✅ Report exported to: {filename}")
    
    # Verify file exists
    if os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"✅ File created successfully ({file_size} bytes)")
        
        # Show first few lines
        print(f"\nPreview of {filename}:")
        print("-" * 70)
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:15]
            print(''.join(lines))
        print("..." if len(lines) > 15 else "")
    else:
        print("❌ File was not created!")
    
    return filename

def test_batch_export():
    """Test batch conflict checking"""
    print("\n" + "="*70)
    print("TEST: Batch Conflict Check")
    print("="*70)
    
    # List of names to check
    names_to_check = [
        "John dela Cruz",
        "ABC Corp",
        "New Client XYZ",
        "Singapore Holdings",
        "Fresh Start Company"
    ]
    
    print(f"\nChecking {len(names_to_check)} names:")
    for name in names_to_check:
        print(f"  - {name}")
    
    # Perform batch check
    results = batch_conflict_check(names_to_check)
    
    # Generate summary
    summary = generate_batch_summary(results)
    print("\n" + summary)
    
    # Export summary to file
    filename = f"batch_conflict_summary_{results[0].search_timestamp.strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(f"\n✅ Batch summary exported to: {filename}")
    
    return filename

def test_custom_filename():
    """Test exporting with custom filename"""
    print("\n" + "="*70)
    print("TEST: Custom Filename Export")
    print("="*70)
    
    search_name = "ABC Corporation"
    custom_filename = "my_conflict_report.txt"
    
    print(f"\nChecking conflicts for: {search_name}")
    result = perform_conflict_check(search_name)
    
    # Export with custom filename
    filename = export_report(result, custom_filename)
    print(f"\n✅ Report exported to: {filename}")
    
    return filename

if __name__ == "__main__":
    print("\n" + "="*70)
    print("CONFLICT REPORT EXPORT - TEST SUITE")
    print("="*70)
    
    exported_files = []
    
    # Test 1: Single export
    file1 = test_single_export()
    exported_files.append(file1)
    input("\nPress Enter to continue...")
    
    # Test 2: Batch export
    file2 = test_batch_export()
    exported_files.append(file2)
    input("\nPress Enter to continue...")
    
    # Test 3: Custom filename
    file3 = test_custom_filename()
    exported_files.append(file3)
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"\n✅ All export tests completed!")
    print(f"\nGenerated files:")
    for i, filename in enumerate(exported_files, 1):
        if os.path.exists(filename):
            print(f"  {i}. {filename} ✅")
        else:
            print(f"  {i}. {filename} ❌")
    
    print("\n" + "="*70)
    print("You can open these files to review the conflict reports!")
    print("="*70 + "\n")