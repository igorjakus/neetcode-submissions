class TimeMap:

    def __init__(self):
        self.ordered_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.ordered_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        xs = self.ordered_map[key]

        if not xs or timestamp < xs[0][0]:
            return ""

        left = 0
        right = len(xs) - 1

        while left <= right:
            mid = (left + right) // 2

            t, v = xs[mid]
            if t == timestamp:
                return v
            elif t < timestamp:
                left = mid + 1
            else:
                right = mid - 1
        return xs[right][1]

        
