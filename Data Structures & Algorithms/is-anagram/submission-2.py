class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        characters_s = {}
        characters_t = {}
        for char in s:
            if char in characters_s:
                characters_s[char] += 1
            else:
                characters_s[char] = 1
        for char in t:
            if char in characters_t:
                characters_t[char] += 1
            else:
                characters_t[char] = 1
        for key in characters_s:
            if key not in characters_t.keys():
                return False
            if characters_s[key] != characters_t[key]:
                return False
        return True