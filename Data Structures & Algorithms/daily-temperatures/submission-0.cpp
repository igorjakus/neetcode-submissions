class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        vector<int> ans(temperatures.size(), 0);
        stack<pair<int, int>> waitlistForHigher;
        //       index, temperature

        waitlistForHigher.push({0, temperatures[0]});

        for(int i = 1; i < temperatures.size(); i++) {
            while(!waitlistForHigher.empty() && temperatures[i] > waitlistForHigher.top().second) {
                auto [index, temp] = waitlistForHigher.top();
                ans[index] = i - index;
                waitlistForHigher.pop();
            }

            waitlistForHigher.push({i, temperatures[i]});
        }
        return ans;
    }
};