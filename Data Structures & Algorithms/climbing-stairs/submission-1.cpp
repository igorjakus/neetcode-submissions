class Solution {
public:
    int climbStairs(int n) {
        if(n <= 3) return n;
        
        int actual, penultimate = 1, last = 2;
        for(int i = 3; i <= n; i++) {
            actual = last + penultimate;
            penultimate = last;
            last = actual;
        }
        return actual;
    }
};
