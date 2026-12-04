class Solution:
    def rob(self, nums: List[int]) -> int:

        #now choice to either rob first or not
        #run house robber DP on [1:] and [:-1] and take max

        #edge case if there is one house:
        
        def rob_line(arr):
            m = len(arr)
            DP = [0] * (m+1)
            DP[1] = arr[0]

            for i in range(2, m + 1):
                DP[i] = max(DP[i-1], DP[i-2] + arr[i-1])
            return DP[m]

        if len(nums) == 1:
            return nums[0]
        return max(rob_line(nums[1:]), rob_line(nums[:-1]))

        
