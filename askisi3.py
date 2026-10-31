from random import randrange
dict = {}
N = 10
for key in range(1, 6 + 1):
    dict[key] = 0
for _ in range(N):
    key = randrange(1, 6 + 1)
    dict[key] += 1
print(dict)
print()
for i in range(1, 6 + 1):
    print(str(i) + ': ' + str(dict[i] / 1000000) + '%')
