def simple_generator(number):
    i = 2
    while True:
        yield i
        i += 2

r = simple_generator(2)

for i in range(6):
    print(next(r))