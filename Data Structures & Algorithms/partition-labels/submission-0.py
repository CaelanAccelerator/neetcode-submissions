class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        itvs = defaultdict(list[int])
        for i, x in enumerate(s):
            if x not in itvs:
                itvs[x] = [i,i]
            else:
                itvs[x][-1] = max(i, itvs[x][-1])
        
        itvsort = sorted(itvs.values())
        itvres = []
        for s, e in itvsort:
            if itvres and s < itvres[-1][1]:
                itvres[-1][1] = max(itvres[-1][1], e)
            else:
                itvres.append([s,e])
        return [e - s + 1 for s, e in itvres]