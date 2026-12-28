import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {"+":operator.add, "-":operator.sub, "*":operator.mul,"/": lambda a,b: int(a/b)}
        stack = []
        for string in tokens:
            if string not in ops:
                stack.append(int(string))
            else:
                operation = ops[string]
                top = stack.pop()  
                bottom = stack.pop()
                val = operation(bottom,top)
                stack.append(val)
        return stack[-1]
                



        