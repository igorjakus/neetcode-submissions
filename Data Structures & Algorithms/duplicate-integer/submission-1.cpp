class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> prev;
        for(const auto x: nums) {
            if (prev.find(x) != prev.end()) {
                return true;
            }
            prev.insert(x);
        }
        return false;
    }
};
