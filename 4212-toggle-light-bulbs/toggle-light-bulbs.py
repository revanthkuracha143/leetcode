from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d=Counter(bulbs)
        a=[]
        for key,values in d.items():
            if d[key]%2!=0:
                a.append(key)
        a.sort()
        return a