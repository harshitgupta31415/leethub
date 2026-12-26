class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        i=0
        while i<=len(bulbs):
            if i<len(bulbs)-1 and bulbs[i] in bulbs[i+1:]:
                bulb=bulbs[i]
                bulbs.pop(bulbs.index(bulb))
                i-=1
                bulbs.pop(bulbs.index(bulb))
            i+=1
        bulbs.sort()
        return bulbs