import unittest
import threading
import time
from target_api.app import app
from testforge.ga_engine import TestForgeGA

class TestAPIWithGA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Start the Target API in a background thread so we can test it
        cls.server_thread = threading.Thread(target=app.run, kwargs={'port': 5000, 'use_reloader': False})
        cls.server_thread.daemon = True
        cls.server_thread.start()
        
        # Give the Flask server a second to start up
        time.sleep(1)

    def test_api_robustness_with_ga(self):
        print("\n--- Starting TestForge API Validation ---")
        
        # Initialize our Genetic Algorithm engine
        # We run for 20 generations, with 10 solutions per generation
        ga_tester = TestForgeGA(
            target_base_url="http://127.0.0.1:5000/api", # Changed this line
            num_generations=50,                          # Increased generations
            sol_per_pop=30                               # Increased population
        )

        
        # Run the algorithm to evolve test cases and find bugs
        faults = ga_tester.run()
        
        # If the GA found any faults, print them out
        if faults:
            print(f"\n[!] TestForge discovered {len(faults)} critical edge cases that crash the API:")
            for idx, fault in enumerate(faults):
                print(f"   Fault {idx+1}: Payload {fault}")
                
        # The test passes ONLY if no faults were discovered
        self.assertEqual(len(faults), 0, f"TestForge found {len(faults)} vulnerabilities in the API!")

if __name__ == '__main__':
    unittest.main()
