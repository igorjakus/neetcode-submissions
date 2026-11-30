class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        # invariants: 
        # |len(maxheap) - len(minheap)| <= 1
        # for every i, j: maxheap[i] <= minheap[j]

    def addNum(self, num: int) -> None:
        a = -self.maxheap[0] if len(self.maxheap) >= 1 else float("-inf")
        b = self.minheap[0] if len(self.minheap) >= 1 else float("inf")
        # a <= b from our invariant

        if num < b:
            heapq.heappush(self.maxheap, -num)
        else:
            heapq.heappush(self.minheap, num)
        
        # now we have to fix heaps size invariant
        if len(self.maxheap) == len(self.minheap) + 2:
            val = -heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, val)
        elif len(self.minheap) == len(self.maxheap) + 2:
            val = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -val)

    def findMedian(self) -> float:
        if len(self.minheap) == len(self.maxheap):
            return (self.minheap[0] + -self.maxheap[0]) / 2
        elif len(self.minheap) == len(self.maxheap) + 1:
            return self.minheap[0]
        elif len(self.maxheap) == len(self.minheap) + 1:
            return -self.maxheap[0]

    # 2 1 3 5 4 6 9 10 8 7
    # 2 1 4 3 6 | 5 7 9 8 10
        
""" SegmentTree:
We have only num in [-100_000, 100_000]
We could build SegmentTree with sum of counts of subtree in every node
Then with easy going left/right in tree we could find median
Unfortunately it's O(logn) for both operations
What additional benefits we have?
Easy to find minimum, maximum, k-th value, etc.

Self-Balacing BST:
Maybe some self-balancing binary tree would work here, but we would like to guarantee
that at the root (or near it) there's median so it's O(1) work to find it

PriorityQueue"""


