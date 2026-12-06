data_analyst = {'Python', 'SQL', 'PowerBI', 'Tableau', 'Excel', 'Pandas'}
backend_dev = {'Python', 'Git', 'Django', 'SQL', 'Docker', 'Postman'}

print(f"Data analyst:\n{', '.join(sorted(data_analyst))}")
print(f"Backend Developer:\n{', '.join(sorted(backend_dev))}")
print()

#Set operations
union = data_analyst | backend_dev
intersection = data_analyst & backend_dev
diff = data_analyst - backend_dev
sym_diff = data_analyst ^ backend_dev

#Result display
print(f"Union:\n{', '.join(sorted(union))}")
print(f"Intersection:\n{', '.join(sorted(intersection))}")
print(f"Difference:\n{', '.join(sorted(diff))}")
print(f"Symmetric Difference:\n{', '.join(sorted(sym_diff))}")
