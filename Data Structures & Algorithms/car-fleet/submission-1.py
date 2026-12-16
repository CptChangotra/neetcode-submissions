class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # car specs = position and speed at idx i for a car
        # they travel for target miles

        # overtaking not allowed, only going along.
        # possibly a cap to be used with max(a, b)

        # car fleet, a bunch of cars at the same position and the same speed

        # return: | different car fleets |

        pairs = [(position[i], speed[i]) for i in range(len(position))]
        fleets = curtime = 0  # a car's position is always < than target at the start, so it's fine to start curtime at 0 (no fleet will be at target at time 0)
        
        for dist, speed in sorted(pairs)[::-1]:
            destination_time = (target - dist)/speed
            if curtime < destination_time:
                fleets += 1
                curtime = destination_time

        return fleets