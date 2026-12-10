class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {
            "(": ")",
            "[": "]",
            "{": "}"
        }

        for char in s:
            if char in brackets:
                stack.append(brackets[char])
            else:
                if not stack or stack.pop() != char:
                    return False
        return len(stack) == 0