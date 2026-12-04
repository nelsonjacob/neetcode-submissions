class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    
        slowest_time = 0
        fleet_counts = 0
        for pos, spd in sorted(zip(position, speed), reverse=True):
            time = (target - pos) / spd
            # Only add to stack if it doesn't catch up to the fleet ahead

            if time > slowest_time:
                slowest_time = time
                fleet_counts += 1



        return fleet_counts