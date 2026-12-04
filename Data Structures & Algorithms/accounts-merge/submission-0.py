class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        djs = [-1 for _ in range(len(accounts))]

        def find(x):
            if djs[x] < 0:
                return x
            djs[x] = find(djs[x])
            return djs[x]

        def union(a, b):
            fa = find(a)
            fb = find(b)
            if fa == fb:
                return 
            if -djs[fb] > -djs[fa]:
                djs[fb] += djs[fa]
                djs[fa] = fb
            else:
                djs[fa] += djs[fb]
                djs[fb] = fa

        dct = {}
        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                if email not in dct:
                    dct[email] = i
                union(i, dct[email])

        idxToEmails = defaultdict(list)
        for e, i in dct.items():
            idx = find(i)
            idxToEmails[idx].append(e)
            

        res = []
        for i, e in idxToEmails.items():
            res.append([accounts[i][0]] + sorted(e))

        return res
                



    