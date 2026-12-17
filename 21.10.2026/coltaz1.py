def collatz(x):
    num_seq = [x]
    if x < 1:
       return []
    while x > 1:
       if x % 2 == 0:
         x = x / 2
       else:
         x = 3 * x + 1
   
       num_seq.append(x)    
    return num_seq

print(collatz(12))

print(collatz(19))



def collatz(x):
    if x < 1:
        return

    while x > 1:
        print(x)

        if x % 2 == 0:
            x = x // 2
        else:
            x = 3 * x + 1

    print(1)


collatz(6)

def collatz(x):
    if x < 1:
        return

    while x > 1:
        print(x, end=" ")

        if x % 2 == 0:
            x = x // 2
        else:
            x = 3 * x + 1

    print(1)


collatz(6)

