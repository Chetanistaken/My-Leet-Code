class Solution:
    def evalRPN(self, tokens):
        stack = []
        for t in tokens:
            if t in "+-*/":
                b, a = stack.pop(), stack.pop()
                stack.append(
                    a+b if t == "+" else
                    a-b if t == "-" else
                    a*b if t == "*" else
                    int(a/b)
                )
            else:
                stack.append(int(t))
        return stack[-1]