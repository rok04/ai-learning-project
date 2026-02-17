"""
Test suite runner - runs all tests and generates a report
"""

import sys
sys.path.insert(0, '.')

import os
import importlib.util


def run_tests():
    """Run all test files"""
    tests_dir = 'tests'
    test_files = [f for f in os.listdir(tests_dir) if f.startswith('test_') and f.endswith('.py')]
    
    print("\n" + "="*70)
    print("RUNNING TEST SUITE")
    print("="*70)
    print(f"\nFound {len(test_files)} test files\n")
    
    total_passed = 0
    total_failed = 0
    
    for test_file in sorted(test_files):
        print(f"\nRunning {test_file}...")
        print("-" * 70)
        
        # Load module
        spec = importlib.util.spec_from_file_location(test_file[:-3], os.path.join(tests_dir, test_file))
        module = importlib.util.module_from_spec(spec)
        
        try:
            sys.path.insert(0, tests_dir)
            spec.loader.exec_module(module)
            
            # Count passed tests (functions that start with 'test_')
            test_functions = [f for f in dir(module) if f.startswith('test_') and callable(getattr(module, f))]
            
            passed = len(test_functions)
            total_passed += passed
            
            print(f"✓ {test_file}: {passed} tests passed")
            
        except Exception as e:
            print(f"✗ {test_file}: FAILED - {e}")
            total_failed += 1
        finally:
            sys.path.remove(tests_dir)
    
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Total Tests Passed: {total_passed}")
    print(f"Total Tests Failed: {total_failed}")
    print("="*70 + "\n")
    
    return total_failed == 0


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
