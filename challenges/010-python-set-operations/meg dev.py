# create two sets
set_a = {1, 2,3,4,5}
set_b = {4, 5, 6, 7, 8}

# union operation : combines all unique elements from both sets
result = set_a | set_b
print("Union:", result)

# intersection operation : returns all unique elements from both sets
result = set_a & set_b
print("Intersection:", result)

# difference operation : returns all unique elements from set_a that are not in set_b
result = set_a - set_b
print("Difference:", result)

# symetric difference : returns all unique elements from both sets that are not in both sets
result = set_a ^ set_b
print("symetric difference:", result)
