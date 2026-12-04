class Solution:
    def rob(self, nums: List[int]) -> int:
        
        #bottom up approach (not recursive)
        #dp[i] = max rob using first i = OPT(i)
        #2 cases for OPT(i)
                    #not rob: OPT(i-1)
                    #rob: OPT(i-2) + cost[i]
            #OPT(i) = max(dp[i-1], dp[i-2] + nums[i-1])

        #n equal number of houses
        n = len(nums)
        #initalize dp array n+1
        DP = [0] * (n+1)
        DP[0] = 0
        DP[1] = nums[0]
        
        #for each step (2->n)
        for i in range(2, n+1):
            #Update DP table with OPT(i)
            DP[i] = max(DP[i-1], DP[i-2] + nums[i-1])
        
        #return cost at n
        return DP[n]
        