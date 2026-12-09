class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # [x: 3, y: 2, z: 1]
        # we need raminder to check whether the task need to call
        # using max_heap.pop to pop the first task then move to another task
        # using cooldown (remain, cycle + n) to check when to start another task of 2nd X

        max_heap = [-t for t in Counter(tasks).values() ]
        heapq.heapify(max_heap)
        cool = deque()
        cycle = 0

        while max_heap or cool:
            cycle += 1
            if max_heap:
                remain = heapq.heappop(max_heap) + 1
                if remain < 0:
                    cool.append((remain, cycle + n))

            if cool and cool[0][1] == cycle:
                heapq.heappush(max_heap, cool.popleft()[0])
        return cycle
