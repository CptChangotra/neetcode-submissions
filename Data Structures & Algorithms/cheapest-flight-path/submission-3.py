class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0

        for i in range(k + 1):
            roundPrices = prices.copy()
            for frm, to, prc in flights:
                if prices[frm] == float('inf'): continue
                if prices[frm] + prc < roundPrices[to]:
                    roundPrices[to] = prices[frm] + prc
            prices = roundPrices

        return -1 if prices[dst] == float('inf') else prices[dst]