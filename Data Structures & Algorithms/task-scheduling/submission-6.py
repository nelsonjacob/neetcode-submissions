from collections import deque, Counter

import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        counts = Counter(tasks)
        heap = [-c for c in counts.values()]
        heapq.heapify(heap)

        cooldown = deque() # (remaining_count, time)

        time = 0

        while heap or cooldown:
            time += 1

            if heap:
                count_remaining = heapq.heappop(heap) + 1
                if count_remaining < 0:
                    cooldown.append((count_remaining, time + n))
            else:

                # we could not get anything up to the point time, suggesting we need to go to the cooldown

                time = cooldown[0][1]

            

            # end by getting all values in cooldown <= time

            while cooldown and cooldown[0][1] <= time:
                remaining, _ = cooldown.popleft()
                heapq.heappush(heap, remaining)

        return time