pizzas = ['pepperoni', 'margherita', 'bbq chicken']
for pizza in pizzas:
    print(f"I like {pizza} pizza.")

print("I really love pizza!")

animials = ['dog', 'cat', 'rabbit']
for animal in animials:
    print(f"A {animal} would make a great pet.")

print("Any of these animals would make a great pet!")

my_pizzas = ['pepperoni', 'margherita', 'bbq chicken']
friend_pizzas = my_pizzas[:]

my_pizzas.append('hawaiian')
friend_pizzas.append('vegetarian')

print("My favorite pizzas are:")
for pizza in my_pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)