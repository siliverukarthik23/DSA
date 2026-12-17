class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        d=[]
        n=len(nums)
        if n<=2:
            return n
        left=[2]*n
        right=[2]*n
        for i in range(1,n):
            if nums[i]-nums[i-1]==(nums[i-1]-nums[i-2] if i>=2 else None):
                left[i]=left[i-1]+1
        for i in range(n-2,-1,-1):
            if i+2<n and nums[i]-nums[i+1]==nums[i+1]-nums[i+2]:
                right[i]=right[i+1]+1
        ans=max(max(left),max(right))
        print(ans)
        print(left,right)
        for i in range(n):
            ans=max(ans,3)
            if i>=2:
                d=nums[i-1]-nums[i-2]
                ans=max(ans,left[i-1]+1)
            if i<n-2:
                d=nums[i+2]-nums[i+1]
                ans=max(ans,right[i+1]+1)
            if 0<i<n-1:
                diff=nums[i+1]-nums[i-1]
                if diff%2==0:
                    d=diff//2
                    l=1
                    r=1
                    if i>=2 and nums[i-1]-nums[i-2]==d:
                        l=left[i-1]
                    if i+2<n and nums[i+2]-nums[i+1]==d:
                        r=right[i+1]
                    ans=max(ans,l+r+1)
        return min(ans,n)
