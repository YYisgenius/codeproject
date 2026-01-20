items = ['Python', 'Java', 'C++', 'Kotlin', 'Swift']
items.sort()
print(items)  

items1 = []
for i in range(1,100):
    if i % 3 == 0 and i % 5 == 0:
        items1.append(i)
print(items1)

items = [i for i in range(1, 100) if i % 3 == 0 and i % 5 == 0]
print(items)

scores = [[95, 83, 92], [80, 75, 82], [92, 97, 90], [80, 78, 69], [65, 66, 89]]
print(scores[0])
print(scores[0][1])