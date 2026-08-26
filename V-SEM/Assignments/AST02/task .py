from typing import List

def Check_Palindrome(N: int, S: str) -> bool:
    left, right = 0, N - 1

    while left < right:
        if S[left] != S[right]:
            s1 = S[left + 1:right + 1]
            s2 = S[left:right]
            return s1 == s1[::-1] or s2 == s2[::-1]
        left += 1
        right -= 1

    return True


if __name__ == '__main__':
    N = int(input())
    S = input()
    print(Check_Palindrome(N, S))