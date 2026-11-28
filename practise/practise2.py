def count(n, seen={}):
    seen[n] = seen.get(n, 0) + 1
    return seen

print(count("a"))
print(count("b"))
print(count("a"))