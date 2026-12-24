class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        return [candy + extraCandies >= max_candies for candy in candies]

solve = Solution().kidsWithCandies

assert solve([2, 3, 5, 1, 3], 3) == [True, True, True, False, True]
assert solve([4, 2, 1, 1, 2], 1) == [True, False, False, False, False]
assert solve([12, 1, 12], 10) == [True, False, True]
print("ok")
