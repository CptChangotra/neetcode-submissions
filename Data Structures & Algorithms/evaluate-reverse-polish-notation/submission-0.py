class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # initialize a stack
        # iterate over the array
        # operand operand operator
        # fetch two numbers, and then the operand
        # when stack = 3, evaluate the stack and push the result
        # repeat from line 4 comment

        stack = []

        for i in tokens:
            match i:
                case "+":
                    stack.append(stack.pop() + stack.pop())
                case "-":
                    num2, num1 = stack.pop(), stack.pop()
                    stack.append(num1 - num2)
                case "*":
                    stack.append(stack.pop() * stack.pop())
                case "/":
                    num2, num1 = stack.pop(), stack.pop()
                    stack.append(int(num1 / num2))
                case _:
                    stack.append(int(i))

        return stack[-1]