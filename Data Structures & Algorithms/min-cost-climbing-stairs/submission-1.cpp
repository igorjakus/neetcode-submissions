class Solution {
public:
    int minCostClimbingStairs(vector<int>& cost) {
        int n = cost.size();
        if(n == 0 || n == 1) return 0;

        int prevprev = 0; // first floor
        int prev = 0;     // snd floor

        int mincost = INT_MAX;
        for(int i = 2; i <= n; i++) {
            mincost = min(prev + cost[i - 1], prevprev + cost[i - 2]);
            prevprev = prev;
            prev = mincost;
        }
        return mincost;
    }
};
