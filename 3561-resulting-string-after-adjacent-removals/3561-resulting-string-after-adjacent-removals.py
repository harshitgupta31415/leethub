class Solution:
    def resultingString(self, s: str) -> str:
        l=[]
        for i in s:
            if l and abs(ord(l[-1])-ord(i)) in {1,25}:
                l.pop()
            else:
                l.append(i)
        return "".join(l)


        '''
        i=0
        while True:
            change=False
            i=0
            while i+1<len(s):
                if abs(ord(s[i])-ord(s[i+1])) in {1,25}:
                    s=s[:i]+s[i+2:]
                    change=True
                    i=0
                else:
                    i+=1
            if not change:
                break
            i+=1      
        return s
        '''
