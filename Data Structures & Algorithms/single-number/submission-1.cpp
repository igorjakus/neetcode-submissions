class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int xorr = 0 ^ nums[0];
        for(int i = 1; i < nums.size(); i++) {
            xorr ^= nums[i];
        }
        return xorr;
    }
};
