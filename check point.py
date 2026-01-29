#questoin 1
numbers = [2,3,6]
result = 1
for num in numbers:
    result = result * num
print(result)

##questoin 2
simple_list = [(2,1), (1,2), (2,3),(4,4), (2,5)]
simple_list.sort(key=lambda bro: bro[1])
print(simple_list)

###questoin 3

d1 = {'a': 100, 'b': 200, 'c':300}
d2 = {'a': 300, 'b': 200, 'd':400}

result= {}
for key in d1:
    if key in d2:
        result[key] = d1[key] + d2[key]
    else:
        result[key] = d1[key]

for key in d2:
    if key not in d1:
        result[key] = d2[key]
print(result)

###questoin 4

n = 8
result = {}

for i in range(1, n+1):
    result[i] = i*i
print(result)

####questoin 5

list= [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
list.sort(key=lambda x: float(x[1]), reverse=True)
print(list)

#####questoin 6

my_set = {0, 1, 2, 3, 4}
print("Original set:", my_set)

for item in my_set:
    print("Item:",item)

my_set.add(5)
print("Set after adding 5:", my_set)

my_set.remove(2)
print("Set after removing 2:", my_set)
