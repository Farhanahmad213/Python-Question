fruits = []

for i in range(4):
    fruit = input(f"Enter fruit {i+1}: ")   # ✅ input ko alag variable me lo
    fruits.append(fruit)                    # ✅ fir usse list me daalo

print("List of fruits:", fruits)
