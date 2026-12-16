class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(position[i], speed[i]) for i in range(len(position))]
        stack = []

        # sorted descendingly according to position
        for pos, speed in sorted(pairs)[::-1]:
            currTime = (target - pos) / speed
            stack.append(currTime)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)