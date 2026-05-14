import coverage
import unittest
import sys
import os

def main():
    print("Starting Coverage Tracking...")
    # Initialize coverage, specifically tracking our target_api folder
    cov = coverage.Coverage(source=['target_api'])
    cov.start()

    # Discover and run all test files inside the 'tests' directory
    loader = unittest.TestLoader()
    suite = loader.discover('tests', pattern='test_*.py')
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Stop tracking code coverage once tests are done
    cov.stop()
    cov.save()

    print("\n--- Generating Coverage Reports ---")
    # Generate HTML coverage report (creates an htmlcov folder)
    cov.html_report(directory='htmlcov')
    print("✅ Generated HTML report in the 'htmlcov/' directory.")
    
    # Generate JSON coverage report
    cov.json_report(outfile='coverage.json')
    print("✅ Generated JSON report as 'coverage.json'.")

    # If the tests failed (vulnerabilities detected)
    if not result.wasSuccessful():
        print("\nTestForge successfully detected vulnerabilities in the API!")
        sys.exit(1)

if __name__ == "__main__":
    # Ensure we are running from the correct directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
