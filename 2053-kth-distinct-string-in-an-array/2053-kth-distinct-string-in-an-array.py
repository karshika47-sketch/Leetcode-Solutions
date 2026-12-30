class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        th={}
        for ch in arr:
            th[ch]=th.get(ch,0)+1
        for ch in arr:
            if th[ch]==1:
                k-=1
            if k==0:
                return ch
        return ""                

        