import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

def run_apriori(data, name):
    # Convert 1/0 to True/False to satisfy the library and remove warnings
    df = pd.DataFrame(data).astype(bool)
    
    # Lowered min_support to 0.4 so it finds patterns in small datasets
    frequent = apriori(df, min_support=0.4, use_colnames=True)
    
    # Lowered min_threshold to 0.5 to ensure rules are generated
    rules = association_rules(frequent, metric="confidence", min_threshold=0.5, num_itemsets=len(frequent))
    
    print(f"\n--- {name} ---")
    if rules.empty:
        print("No rules found. Try lowering thresholds further.")
    else:
        print(rules[['antecedents', 'consequents', 'support', 'confidence']])

# EXAMPLE 1: Grocery Store (Milk/Bread)
data1 = {
    'Milk': [1, 1, 0, 1, 1], 
    'Bread': [1, 1, 1, 0, 1], 
    'Eggs': [0, 1, 1, 1, 0]
}
run_apriori(data1, "Example 1: Grocery Store")

# EXAMPLE 2: Tech Shop (Laptop/Mouse)
data2 = {
    'Laptop': [1, 1, 0, 1, 1], 
    'Mouse': [1, 0, 1, 1, 1], 
    'Monitor': [0, 1, 1, 1, 1]
}
run_apriori(data2, "Example 2: Tech Shop")