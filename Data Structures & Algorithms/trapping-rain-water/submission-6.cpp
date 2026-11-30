class Solution {
public:
    int trap(vector<int>& heights) {
        int sum = 0;
        
        int left = 0, right = heights.size() - 1;
        int maxLeft = heights[left], maxRight = heights[right];

        while(left < right) {
            if(maxLeft < maxRight) {
                left++;
                maxLeft = max(maxLeft, heights[left]);
                sum += maxLeft - heights[left];
            }
            else {
                right--;
                maxRight = max(maxRight, heights[right]);
                sum += maxRight - heights[right];
            }
        }
        return sum;
    }
};