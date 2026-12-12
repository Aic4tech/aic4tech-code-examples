# Before: one tangled function. After: small named steps, same result.
def clean(name): return name.strip().title()
def greet(name): return f"Hello, {clean(name)}"
assert greet("  ahmed ") == "Hello, Ahmed"
print(greet("  ahmed "))
