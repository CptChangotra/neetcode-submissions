class Solution:
    def isValid(self, s: str) -> bool:
        # implement a stack
        # iterate through the array
        # if opening -> push to stack
        # if closing -> pop the stack and check for opening

        stk = []

        for i in range(len(s)):
            if len(s) == 1 or len(s) == 0: return False

            c = s[i]
            if c == '[' or c == '{' or c == '(':
                stk.append(c)
                continue

            if c == '}':
                if len(stk) == 0 or stk.pop() != '{': return False
            if c == ')':
                if len(stk) == 0 or stk.pop() != '(': return False
            if c == ']':
                if len(stk) == 0 or stk.pop() != '[': return False
        
        if len(stk) != 0: return False
        else: return True