class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int l = 0;
        int r = numbers.size() - 1;
        int sum = numbers[l] + numbers[r];

        while(sum != target) {
            if(sum < target) {
                sum -= numbers[l];
                l++;
                sum += numbers[l];
            }

            else {
                sum -= numbers[r];
                r--;
                sum += numbers[r];
            }
        }
        return {l+1, r+1};
    }
};
