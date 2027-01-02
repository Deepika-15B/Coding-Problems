class Solution:
    def secondHighest(self, s: str) -> int:
        t = set()
        for i in s:
            if i.isdigit():
                t.add(i)
        sorted_t = sorted(t, reverse = True)

        l = list(sorted_t)
        if len(l)<2:
            return -1

        res = l[1]
        return int(res)


        