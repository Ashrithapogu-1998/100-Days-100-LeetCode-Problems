import heapq

class Solution:
    def networkDelayTime(self, times, n, k):
        graph = {}

        for u, v, w in times:
            if u not in graph:
                graph[u] = []

            graph[u].append((v, w))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0

        min_heap = [(0, k)]

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if time > dist[node]:
                continue

            if node in graph:
                for neighbor, weight in graph[node]:
                    new_time = time + weight

                    if new_time < dist[neighbor]:
                        dist[neighbor] = new_time
                        heapq.heappush(
                            min_heap, (new_time, neighbor)
                        )

        answer = max(dist[1:])

        if answer == float('inf'):
            return -1

        return answer
        
