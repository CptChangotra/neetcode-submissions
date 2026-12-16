class Solution:
    def isValid(self, s: str) -> bool:
        # implement a stack
        # iterate through the array
        # if opening -> push to stack
        # if closing -> pop the stack and check for opening

        stk = []
        closeToOpen = {')': '(', '}': '{', ']': '['}

        for c in s:
            if c in closeToOpen:
                if stk and stk[-1] == closeToOpen[c]:
                    stk.pop()
                else:
                    return False
            else:
                stk.append(c)
        
        if len(stk) != 0: return False
        else: return True