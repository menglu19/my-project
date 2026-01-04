foods = ("apple", "banana", "carrot", "date", "eggplant")
for food in foods:
    print(food) 

foods = ("apple", "banana", "carrot", "date", "eggplant")
foods[0] = "grape"

foods = ("apple", "banana", "carrot", "date", "eggplant")
print("Orignal foods:")
for food in foods:
    print(food) 

foods = ("beef", "orange", "meat", "paotao", "grape")
print("\nModified foods:")
for food in foods:
    print(food)