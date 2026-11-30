class Solution {
public:
    int calcArea(vector<int>& heights, int l, int r) {
        return min(heights[l], heights[r]) * (r - l);
    }

    int maxArea(vector<int>& heights) {
        int l = 0;
        int r = heights.size() - 1;
        int area = calcArea(heights, l, r);
        int max_area = area;

        while(l < r) {
            if(heights[l] <= heights[r]) {
                l++;
            }
            else {
                r--;
            }
            area = calcArea(heights, l, r);
            max_area = max(area, max_area);
        }
        return max_area;
    }
};
