import random

def genetic_algo(target_dna, label):
    pop_size = 8
    genome_len = len(target_dna)
    pop = [[random.randint(0, 1) for _ in range(genome_len)] for _ in range(pop_size)]

    for gen in range(15):
        pop = sorted(pop, key=lambda g: sum(1 for i, j in zip(g, target_dna) if i == j), reverse=True)
        # Simple Crossover + Mutation
        next_gen = pop[:2]
        while len(next_gen) < pop_size:
            child = pop[0][:genome_len//2] + pop[1][genome_len//2:]
            if random.random() < 0.2: child[random.randint(0, genome_len-1)] ^= 1
            next_gen.append(child)
        pop = next_gen
    
    print(f"{label} Final Best: {pop[0]}")

# EXAMPLE 1: Evolving a "High Energy" sequence
genetic_algo([1, 1, 1, 1, 1], "Example 1 (All Ones)")

# EXAMPLE 2: Evolving an "Alternating" pattern
genetic_algo([1, 0, 1, 0, 1], "Example 2 (Alternating)")