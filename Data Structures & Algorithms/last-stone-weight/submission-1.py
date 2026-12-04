import heapq


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:


        negated_stones = [-stone for stone in stones]

        heapq.heapify(negated_stones)


        while len(negated_stones) > 1:

            y = -1 * heapq.heappop(negated_stones)
            x = -1 * heapq.heappop(negated_stones)

            if x == y:
                continue
            # implied that x < y

            heapq.heappush(negated_stones, -1 * (y - x))


        return negated_stones[0] * -1 if negated_stones else 0



        