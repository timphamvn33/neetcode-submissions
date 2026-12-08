class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # brute force pattern
        mp = defaultdict(list)
        dists = []
        results = []
        for p in points:
            dist = p[0] ** 2 + p[1] ** 2
            dists.append(dist)
            mp[dist].append(p)
        heapq.heapify(dists)
        for _ in range(k):
            min_d = heapq.heappop(dists)
            results.append(mp[min_d].pop())
            
        return results
            
