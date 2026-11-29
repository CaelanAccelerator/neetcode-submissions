class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        numP = 0
        take = sorted([(i, p) for p, i, _ in trips])
        drop = sorted([(i, p) for p, _, i in trips])
        
        j = 0
        for itake, p in take:
            while drop[j][0] <= itake:
                numP -= drop[j][1]
                j += 1
            numP += p
            if numP > capacity:
                return False
        return True
