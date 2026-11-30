class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> counter;
        for(const auto& x: nums) {
            counter[x]++;
        }

        vector<vector<int>> freq(nums.size() + 1);
        for(const auto& pair: counter) {
            freq[pair.second].push_back(pair.first);
        }
    
        vector<int> ans;
        for(int i = freq.size() - 1; i > 0; i--) {
            for(const auto& num: freq[i]) {
                ans.push_back(num);
                if(ans.size() == k) {
                    return ans;
                }
            }
        }
        return ans;
    }
};