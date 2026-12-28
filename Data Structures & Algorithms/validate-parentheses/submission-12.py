class Solution:
    def isValid(self, s: str) -> bool:
        dictionary = {'}':'{',']':'[',')':'('}
        stack = []
        for char in reversed(s):
            if char == '}' or char == ')' or char == ']':
                stack.append(dictionary[char])
            elif char == '{' or char == '[' or char == '(':
                if stack:
                    top_of_stack_char = stack[-1]
                    if char == top_of_stack_char:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
                
        return not stack
            

        