from collections import deque, Counter

import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        heap = [-c for c in counts.values()]
        heapq.heapify(heap)

        cooldown = deque()

        time = 0

        while heap or cooldown:

            time += 1

            if heap:
                remaining = heapq.heappop(heap)
                remaining += 1

                if remaining < 0:
                    cooldown.append((remaining, time + n))
            
            else:

                time = cooldown[0][1]

            while cooldown and cooldown[0][1] <= time:
                remaining, _ = cooldown.popleft()
                heapq.heappush(heap, remaining)
            
        return time
