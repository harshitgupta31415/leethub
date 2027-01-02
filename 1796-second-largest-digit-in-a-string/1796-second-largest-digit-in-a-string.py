class Solution:
    def secondHighest(self, s: str) -> int:
        mx,mx2=-1,-1
        for i in s:
            if i.isdigit() :
                if int(i)>mx:
                    mx,mx2=int(i),mx
                elif mx2<int(i)<mx:
                    mx2=int(i)
        return mx2