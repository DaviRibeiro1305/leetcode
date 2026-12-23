class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged = [a + b for a, b in zip(word1, word2)]
        min_len = min(len(word1), len(word2))
        return "".join(merged) + word1[min_len:] + word2[min_len:]


solve = Solution().mergeAlternately

assert solve("abc", "pqr") == "apbqcr"
assert solve("ab", "pqrs") == "apbqrs"
assert solve("abcd", "pq") == "apbqcd"
print("ok")
