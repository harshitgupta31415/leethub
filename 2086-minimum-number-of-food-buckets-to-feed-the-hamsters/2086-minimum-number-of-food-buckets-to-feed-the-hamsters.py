class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return -1 if "HHH" in hamsters or hamsters[:2] == "HH" or hamsters[-2:] == "HH" or hamsters=="H" else hamsters.count("H")- hamsters.count("H.H")


'''        
        if "HHH" in hamsters or hamsters == "H":
            return -1
        if hamsters[:2] == "HH" or hamsters[-2:] == "HH":
            return -1
        if "H" not in hamsters:
            return 0
        l=list(hamsters)
        for i in range(len(l)):
            if l[i] == "H":
                if i > 0 and l[i - 1] == "B":
                    continue
                if i + 1 < len(l) and l[i + 1] == ".":
                    l[i + 1] = "B"
                else:
                    l[i - 1] = "B"
        return l.count("B")
            

'''