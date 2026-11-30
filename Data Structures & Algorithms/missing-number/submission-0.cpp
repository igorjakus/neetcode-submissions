class Solution {
public:
    int missingNumber(vector<int>& nums) {
        vector<bool> set(1001, 0); // O(1) mem
        for(auto x: nums) { // O(n)
            set[x] = 1;
        }

        for(int i = 0; i <= nums.size(); i++) { // O(n)
            if(set[i] == 0) {
                return i;
            }
        }
    }
};
