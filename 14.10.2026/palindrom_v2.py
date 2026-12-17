def next_palindrome_bruteforce(n):
    i = n + 1
    while True:
        s = str(i)
        if s == s[::-1]:
            return i
        i += 1

print(next_palindrome_bruteforce(101))   # 111
