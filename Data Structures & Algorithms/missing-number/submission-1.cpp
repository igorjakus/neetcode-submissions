class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int result = nums.size();
        for(int i = 0; i < nums.size(); i++) {
            result += i - nums[i];
        }
        return result;

        // result = 0 + 1 + ... + n - nums[0] - nums[1] - ...
    }
};
