class Solution {
public:
    static bool comparePairs(const std::pair<int, int>& a, const std::pair<int, int>& b) {
        return a.second > b.second;
    }

    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> counter;
        for(const auto& x: nums) {
            counter[x]++;
        }

        vector<pair<int, int>> topFrequent;
        for(const auto& pair: counter) {
            topFrequent.push_back(pair);
        }

        sort(topFrequent.begin(), topFrequent.end(), comparePairs);
        vector<int> kMostFrequent(k);
        for(int i = 0; i < k; i++) {
            kMostFrequent[i] = topFrequent[i].first;
        }
        return kMostFrequent;
    }
};