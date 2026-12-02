class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    
        stack = []
        for pos, spd in sorted(zip(position, speed), reverse=True):
            time = (target - pos) / spd
            # Only add to stack if it doesn't catch up to the fleet ahead
            if not stack or time > stack[-1]:
                stack.append(time)
        return len(stack)