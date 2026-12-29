import heapq

class Solution:
    def minCostConnectPoints(self, points):
        n = len(points)
        visited = set()
        min_heap = [(0, 0)]
        total_cost = 0

        while len(visited) < n:
            cost, node = heapq.heappop(min_heap)

            if node in visited:
                continue

            visited.add(node)
            total_cost += cost

            x1, y1 = points[node]

            for i in range(n):
                if i not in visited:
                    x2, y2 = points[i]

                    distance = abs(x1 - x2) + abs(y1 - y2)

                    heapq.heappush(min_heap, (distance, i))

        return total_cost
        
