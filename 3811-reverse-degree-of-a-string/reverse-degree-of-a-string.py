class Solution:
    def reverseDegree(self, s: str) -> int:
        sum=0
        for i in range(1,len(s)+1):
            a=ord(s[i-1])-96
            rev=27-a
            sum+=i*rev
        return sum