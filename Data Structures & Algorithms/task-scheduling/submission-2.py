class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cycle = 0
        max_heap = [-t for t in Counter(tasks).values()]
        heapq.heapify(max_heap)
        cool = deque()
        
        while max_heap or cool:
            cycle += 1
            if max_heap:
                remain = heapq.heappop(max_heap) + 1
                if remain < 0:
                    cool.append((remain, cycle + n))
            if cool and cool[0][1] == cycle:
                heapq.heappush(max_heap, cool.popleft()[0])
        return cycle
                


        