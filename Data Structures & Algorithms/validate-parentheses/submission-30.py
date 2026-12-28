class Solution:
    def isValid(self, s: str) -> bool:
        dictionary = {'{':'}','[':']','(':')'}
        stack = []
        for char in s:
            if char == '(' or char == '{' or char == '[':
                stack.append(dictionary[char])
            elif char == ')' or char == '}' or char == ']':
                if stack:
                    top_of_stack = stack[-1]
                    if char == top_of_stack:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        return not stack
            

        