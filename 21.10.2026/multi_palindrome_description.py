#Write a program to find the palindrome notation from the multiply of
#two 4-digit numbers.

#A palindromic number (numeric palindrome) is a number that
#remains the same when its digits are reversed.
#For example, 16461 is “symmetric.”
#The term palindromic comes from palindrome, which refers to a word
#(such as rotor or racecar) whose spelling does not change when its
#letters are reversed. The first 30 (decimal) palindromic numbers
#are: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33, 44, 55,
#66, 77, 88, 99, 101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 202, …

n = 0
for a in range(9999, 100, -1):
    for b in range(a, 100, -1):
        x = a * b
        if x > n:
            s = str(a * b)
            if s == s[::-1]:
                n = a * b
print(n)

n = 0 — stores the largest palindrome found (initially 0).

for a in range(9999, 100, -1): — iterates from 9999 down to 101 (100 is excluded).
This includes 4-digit and 3-digit numbers (down to 101).

for b in range(a, 100, -1): — for a given a, iterates b downward from a (so we don’t repeat pairs (a, b) and (b, a)).

x = a * b — the product.

if x > n: — we only check products that can beat the current maximum (a small optimization).

s = str(a * b) and s == s[::-1] — convert to string and check for a palindrome by reversing (slicing [::-1]).

n = a * b — update the maximum.

print(n) — prints the largest palindrome found during the entire search.

Note on the requirement (only 4-digit)
The task says “two 4-digit numbers.” In your loop the lower bound is 100, so in practice you also allow 3-digit numbers (101–999).
To strictly stick to 4-digit numbers, change the ranges to:

for a in range(9999, 999, -1):      # 9999..1000
    for b in range(a, 999, -1):     # a..1000
        ...
Correction of a small inaccuracy
For 3-digit numbers: 913 × 993 = 906609 (that’s correct).

However, 9999 × 9901 = 99,000,099, not 906,609. 99000099 is a palindrome and a known candidate for the maximum for two 4-digit numbers.

Improved (4-digit only) and faster version
Two simple optimizations:

If a * b <= n, then decreasing b further won’t yield a larger product → we can break the inner loop.

If a * a <= n, then even the best b (equal to a) can’t beat n → we can break the outer loop.

Additionally, let’s store the factors so we can see the pair:

best = 0
best_pair = (None, None) 

for a in range(9999, 999, -1):          # 4-digit only
    if a * a <= best:                   # nothing can beat current best
        break
    for b in range(a, 999, -1):         # b ≤ a, avoid duplicates
        x = a * b
        if x <= best:
            break                       # further b will only decrease x
        s = str(x)
        if s == s[::-1]:                # palindrome test
            best = x
            best_pair = (a, b)
            break                       # for this a there is no larger b

print(best, best_pair)
What will you get? In practice, the result is usually 99,000,099 from the pair (9999, 9901) — a classic palindrome for two 4-digit numbers.


 
