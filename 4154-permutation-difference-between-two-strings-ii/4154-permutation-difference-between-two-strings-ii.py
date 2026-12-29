class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        arr=[]
        for i in range(len(s)):
            arr.append([ord(s[i]),i])
        matrix=[]
        for i in range(len(t)):
            matrix.append([ord(t[i]),i])
        arr.sort()
        matrix.sort()
        diff=0
        for i in range(len(arr)):
            diff+=abs(arr[i][1]-matrix[i][1])
        return diff            
        