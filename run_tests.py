#!/usr/bin/env python3
"""
Test runner for BlitzHDDOptimizer.

This script provides an easy way to run all tests with various options.
"""

import sys
import os
import subprocess
import argparse


def run_tests_with_pytest(test_path="tests/", coverage=False, verbose=False, specific_file=None):
    """Run tests using pytest."""
    cmd = ["python", "-m", "pytest"]
    
    if specific_file:
        cmd.append(specific_file)
    else:
        cmd.append(test_path)
    
    if verbose:
        cmd.append("-v")
    
    if coverage:
        cmd.extend(["--cov=blitz", "--cov-report=html", "--cov-report=term"])
    
    print(f"Running tests with command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True)
        print("\n✅ All tests passed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Tests failed with exit code {e.returncode}")
        return False


def run_tests_with_unittest(test_path="tests/", specific_file=None):
    """Run tests using unittest."""
    if specific_file:
        # Run specific test file
        cmd = ["python", specific_file]
    else:
        # Run all tests in tests directory
        cmd = ["python", "-m", "unittest", "discover", "-s", test_path, "-p", "test_*.py"]
    
    print(f"Running tests with command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True)
        print("\n✅ All tests passed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Tests failed with exit code {e.returncode}")
        return False


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Run BlitzHDDOptimizer tests")
    parser.add_argument("--pytest", action="store_true", help="Use pytest instead of unittest")
    parser.add_argument("--coverage", action="store_true", help="Generate coverage report (pytest only)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--file", "-f", help="Run specific test file")
    parser.add_argument("--test-dir", default="tests/", help="Test directory path")
    
    args = parser.parse_args()
    
    # Check if test directory exists
    if not os.path.exists(args.test_dir):
        print(f"❌ Test directory '{args.test_dir}' not found!")
        sys.exit(1)
    
    # Check if specific file exists
    if args.file and not os.path.exists(args.file):
        print(f"❌ Test file '{args.file}' not found!")
        sys.exit(1)
    
    print("🧪 BlitzHDDOptimizer Test Runner")
    print("=" * 40)
    
    success = False
    
    if args.pytest:
        success = run_tests_with_pytest(
            test_path=args.test_dir,
            coverage=args.coverage,
            verbose=args.verbose,
            specific_file=args.file
        )
    else:
        success = run_tests_with_unittest(
            test_path=args.test_dir,
            specific_file=args.file
        )
    
    if success:
        print("\n🎉 Test execution completed successfully!")
        sys.exit(0)
    else:
        print("\n💥 Test execution failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
