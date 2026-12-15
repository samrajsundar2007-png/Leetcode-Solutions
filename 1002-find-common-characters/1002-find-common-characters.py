class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        com = Counter(words[0])

        for word in words[1:]:
            com &= Counter(word)

        return list(com.elements())