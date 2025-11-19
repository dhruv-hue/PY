a = {1, 2, 3}
b = {3, 4, 5}

# Add single element
a.add(10)  # a becomes {1, 2, 3, 10}

# Add multiple elements
a.update([20, 30])  # a becomes {1, 2, 3, 10, 20, 30}

# Remove an element
a.remove(10)

# Discard (no error if not found)
a.discard(999)

# Union
print(a.union(b))         # {1, 2, 3, 4, 5, 20, 30}
print(a | b)              # same as above

# Intersection
print(a.intersection(b))  # {3}
print(a & b)

# Difference
print(a.difference(b))    # Elements in a but not in b
print(a - b)

# Symmetric Difference
print(a.symmetric_difference(b))  # Elements in a or b but not both
print(a ^ b)

# Subset/Superset/Disjoint
print(a.issubset(b))
print(a.issuperset(b))
print(a.isdisjoint(b))
