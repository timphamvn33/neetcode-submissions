class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # max_heap = [-2, -2]
        # need remain and cool down

        max_heap = [-t for t in Counter(tasks).values()]
        heapq.heapify(max_heap)
        cycle = 0

        cool = deque() #(remain, cycle)
        while max_heap or cool:
            cycle += 1
            if max_heap:
                remain = heapq.heappop(max_heap) + 1
                if remain < 0:
                    cool.append((remain, cycle + n))
            if cool and cool[0][1] == cycle:
                heapq.heappush(max_heap, cool.popleft()[0])
        return cycle

