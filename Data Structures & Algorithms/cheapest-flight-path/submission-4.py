class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n
        prices[src] = 0

        for i in range(k + 1):
            # temporary prices just for a round
            roundPrices = prices.copy()
            # computing for every way possible: Paranoid Bellmann
            for frm, to, prc in flights:
                # Price was discovered in the current n round, so unreliable
                # Only consider prices, from n - 1 round
                if prices[frm] == float('inf'): continue
                # If we find a cheaper price, update the price
                if prices[frm] + prc < roundPrices[to]:
                    roundPrices[to] = prices[frm] + prc
            # Update the matured and confirmed prices for the next round
            prices = roundPrices

        return -1 if prices[dst] == float('inf') else prices[dst]