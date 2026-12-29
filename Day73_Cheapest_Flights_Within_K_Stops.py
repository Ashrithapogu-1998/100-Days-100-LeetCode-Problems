class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        prices = [float('inf')] * n
        prices[src] = 0

        for i in range(k + 1):
            temp = prices[:]

            for u, v, w in flights:
                if prices[u] != float('inf'):
                    new_price = prices[u] + w

                    if new_price < temp[v]:
                        temp[v] = new_price

            prices = temp

        if prices[dst] == float('inf'):
            return -1

        return prices[dst]
