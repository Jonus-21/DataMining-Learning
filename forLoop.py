for i in range(0,5):
    print(i, end=' ')

print() #---------------------------------------

li = [ "I'm", 'learning', 'python'] #similar to array
for x in li:
    print(x, end='')

print()

li = ['geeks', 'for', 'geeks']
for index in range(len(li)):
    print(li[index])

print() #---------------------------------------

tup = (" This ", "is", "a", " tuple ")
for y in tup:
    print(y, end='')

print() #---------------------------------------

str = "abc"
for z in str:
    print(z, end=' ')

print() #---------------------------------------

dic = dict({'x':123, 'y':789})
for x in dic:
    print("%s %d" % (x, dic[x]))

print() #---------------------------------------

set1 = {10, 30, 20}
for x in set1:
    print(x, end=' ')