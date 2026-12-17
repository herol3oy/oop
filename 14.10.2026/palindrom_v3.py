def next_palindrome(n: int) -> int:
    s = str(n + 1)              # strictly greater than n
    L = len(s)
    half = L // 2

    if L % 2 == 0:
        # even length: mirror left -> right
        left = s[:half]
        cand = left + left[::-1]
        if cand > s:
            return int(cand)
        # increment left with carry and mirror again
        left_inc = str(int(left) + 1).zfill(half)
        if len(left_inc) > half:                         # overflow like 99 -> 100
            return int('1' + '0'*(L - 1) + '1')          # e.g. 9999 -> 10001
        return int(left_inc + left_inc[::-1])
    else:
        # odd length: left + mid + reverse(left)
        left = s[:half]
        mid = s[half]
        cand = left + mid + left[::-1]
        if cand > s:
            return int(cand)
        # increment (left+mid) with carry and re-mirror
        inc = left + mid
        inc2 = str(int(inc) + 1).zfill(half + 1)
        if len(inc2) > half + 1:                         # overflow like 9 -> 10
            return int('1' + '0'*(L - 1) + '1')
        left2, mid2 = inc2[:-1], inc2[-1]
        return int(left2 + mid2 + left2[::-1])

# Examples
print(next_palindrome(101))   # 111
print(next_palindrome(1221))  # 1331
print(next_palindrome(9999))  # 10001
