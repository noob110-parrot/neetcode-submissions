class Solution:
    def isValid(self, s: str) -> bool:
        right = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        stack = []
        for i in s:
            if i in right :
                if not stack or stack[-1] != right[i]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return len(stack) == 0
