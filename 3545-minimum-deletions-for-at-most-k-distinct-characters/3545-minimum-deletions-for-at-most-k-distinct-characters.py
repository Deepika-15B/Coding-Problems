class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        c = 0
        for i in s:
            d[i] = d.get(i,0)+1
        sorted_dict = dict(sorted(d.items(), key = lambda item:item[1]))
        
        l = list(sorted_dict.values())

        while len(l)>k:
            le = 0
            c += l[le]
            del l[0]
            
        
        return c


        