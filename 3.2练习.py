list = ['mom', 'dad', 'sister', 'brother']
print(list)
message = f"Dear {list[0]}, {list[1]}, {list[2]}, please come to my party"
print(message)
list[2] = 'friend'
print(list)
message = f"Dear {list[0]}, {list[1]}, {list[2]}, please come to my party"
print(message)
list = ['mom', 'dad', 'sister', 'brother']
list.append('cousin')
list.insert(0, 'grandma')
list.insert(1, 'grandpa')
print(list)
message = f"Dear {list[0]}, {list[1]}, {list[2]}, {list[3]}, {list[4]}, {list[5]},{list[6]} please come to my party"
print(message)
list = ['mom', 'dad', 'sister', 'brother']
print(list)
message = f"Sorry,only two people can come to my party."

popped_list = list.pop()
print(list)
print(f"Sorry {popped_list}, you can't come to the party.")
popped_list = list.pop()
print(list)
print(f"Sorry {popped_list}, you can't come to the party.")
print(f"{list[0]}, you are still invited to the party.")
print(f"{list[1]}, you are still invited to the party.")

del list[0]
print(list)
del list[0]
print(list)