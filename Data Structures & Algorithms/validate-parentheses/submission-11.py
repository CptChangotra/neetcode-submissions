class Solution:
    def isValid(self, s: str) -> bool:
        # implement a stack
        # implement a hashmap
        # check for closing parenthesis as the key of the hashMap
        # if closing parenthesis is preceded by its opening, good, pop it.
        # else something is wrong, return False
        # if opening parenthesis, append it.

        # in the end, the stack should be empty

        stk = []
        closeToOpen = {')': '(', '}': '{', ']': '['}
        # closeToOpen[closingParenthesis] = openingParenthesis

        for c in s:
            if c in closeToOpen:
                if stk and stk[-1] == closeToOpen[c]:
                    stk.pop()
                else:
                    return False
            else:
                stk.append(c)
        
        return True if not stk else False