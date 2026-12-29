class Solution:
    def findItinerary(self, tickets):
        graph = {}

        for start, end in tickets:
            if start not in graph:
                graph[start] = []

            graph[start].append(end)

        for airport in graph:
            graph[airport].sort(reverse=True)

        route = []

        def dfs(airport):
            while airport in graph and graph[airport]:
                next_airport = graph[airport].pop()
                dfs(next_airport)

            route.append(airport)

        dfs("JFK")

        return route[::-1]
        
