class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> hashset(nums.begin(), nums.end());
        int max_seq = 0;

        for(auto x : hashset) {
            if(hashset.find(x - 1) == hashset.end()) {
                int y = x;
                while (hashset.find(y) != hashset.end()) {
                    y++;
                    max_seq = max(max_seq, y - x);
                }
            }
        }
        return max_seq;
    }
};