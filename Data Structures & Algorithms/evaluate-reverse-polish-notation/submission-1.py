class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        ops = {'+', '-', '*', '/'}
        
        for op in tokens:
            if op in ops:
                operand2 = stack.pop()
                operand1 = stack.pop()


                if op == '+':
                    stack.append(operand1 + operand2)
                elif op == '-':
                    stack.append(operand1 - operand2)
                elif op == '*':
                    stack.append(operand1 * operand2)
                elif op == '/':
                    stack.append(int(operand1 / operand2))
            else:
                stack.append(int(op))
        return stack[-1]