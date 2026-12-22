
from collections import defaultdict

class TimeMap:

    def __init__(self):

        self.times = defaultdict(list)


    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append((timestamp, value)) # we can append since it is strictly increasing

    def get(self, key: str, timestamp: int) -> str:


        if key not in self.times:
            return ""

        key_times = self.times[key]

        # we are looking for the value the kv-store has at time t:

        if key_times[0][0] > timestamp:
            return ""

        # if key_times[-1][0] <= timestamp:
        #     return key_times[-1][1]

        low, high = 0, len(key_times) - 1

        while low <= high:
            mid = low + (high - low) // 2

            if key_times[mid][0] == timestamp:
                return key_times[mid][1]
            elif key_times[mid][0] < timestamp:
                low = mid + 1
            else:
                high = mid - 1

            
        return key_times[low-1][1]
