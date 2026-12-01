
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        from math import gcd

        def lcm(x, y):
            return x // gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)

        low, high = 1, 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
