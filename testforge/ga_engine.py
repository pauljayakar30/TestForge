import pygad
import requests
import json

class TestForgeGA:
    def __init__(self, target_base_url, num_generations=50, sol_per_pop=30):
        self.target_base_url = target_base_url
        self.num_generations = num_generations
        self.sol_per_pop = sol_per_pop
        # Now generating 4 parameters: [x, y, age, balance]
        self.num_genes = 4 
        self.discovered_faults = [] 
        
    def fitness_func(self, ga_instance, solution, solution_idx):
        # Decode the genes
        x, y, age, balance = solution[0], solution[1], int(solution[2]), solution[3]
        fitness_score = 0.0
        
        # --- Test 1: Calculate Endpoint ---
        try:
            res1 = requests.post(f"{self.target_base_url}/calculate", 
                                 json={"x": x, "y": y}, timeout=2)
            if res1.status_code >= 500:
                self.discovered_faults.append({"endpoint": "/calculate", "payload": {"x": x, "y": y}})
                fitness_score += 1000.0 # Huge reward for finding the bug!
            else:
                # Reward proximity to target bounds to guide evolution
                fitness_score += (10.0 / (abs(y) + 1.0))
        except:
            pass

        # --- Test 2: User Profile Endpoint ---
        try:
            res2 = requests.post(f"{self.target_base_url}/user_profile", 
                                 json={"age": age, "balance": balance}, timeout=2)
            if res2.status_code >= 500:
                self.discovered_faults.append({"endpoint": "/user_profile", "payload": {"age": age, "balance": balance}})
                fitness_score += 1000.0 # Huge reward for finding the bug!
            else:
                # Reward proximity to target constraints
                fitness_score += (10.0 / (abs(age - 42) + 1.0))
                # Penalize positive balances
                if balance < 0:
                    fitness_score += 2.0
        except:
            pass
            
        return fitness_score

    def run(self):
        # Search space limits for x, y, age, balance
        gene_space = [
            {'low': -100, 'high': 100, 'step': 1},   # x
            {'low': -100, 'high': 100, 'step': 1},   # y
            {'low': 0, 'high': 100, 'step': 1},      # age
            {'low': -1000, 'high': 1000, 'step': 1}  # balance
        ]
        
        ga_instance = pygad.GA(
            num_generations=self.num_generations,
            num_parents_mating=10,
            fitness_func=self.fitness_func,
            sol_per_pop=self.sol_per_pop,
            num_genes=self.num_genes,
            gene_space=gene_space,
            mutation_percent_genes=25, # Lower mutation so it doesn't lose good progress
            suppress_warnings=True
        )
        
        print(f"TestForge GA Engine: Starting evolution for {self.num_generations} generations...")
        ga_instance.run()
        
        # Filter duplicates by converting dict to string and back
        unique = {json.dumps(d, sort_keys=True) for d in self.discovered_faults}
        return [json.loads(d) for d in unique]
