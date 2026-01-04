places = ['beijing', 'xinjiang', 'yunnan', 'hainan', 'liaoning', 'shanghai']
print(places)
print(len(places))

print("\nHere is the sorted list:")
print(sorted(places))

places.sort(reverse=True)
print(places)

places.reverse()
print(places)

places.sort()
print(places)

places.sort(reverse=True)
print(places)