from collections import defaultdict
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        """
        keep track of the stops
        dijkstras?
        """
        if k <= -1:
            return -1

        #make the adjacency list
        g = defaultdict(list)
        for u, v, p in flights:
            g[u].append((v,p))
        
        #make the distance map
        prices = {i : float("inf") for i in range(n)}
        prices[src] = 0
        
        
        heap = [(0, 0, src)]
        while heap:
            # print(heap)
            price, stops, node = heapq.heappop(heap)
            if node == dst:
                return price
            if stops + 1 > k+1:
                continue

            for nbr, price_to_nbr in g[node]:
                nbr_price = price + price_to_nbr
                if (nbr, stops+1) not in prices or nbr_price < prices[(nbr, stops+1)]:
                    prices[(nbr, stops+1)] = nbr_price
                    heapq.heappush(heap, (nbr_price, stops+1, nbr))
        
        return -1


