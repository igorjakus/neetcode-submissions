class Solution {
public:
    int getSum(int a, int b) {
        int res = 0;
        int carry = 0;
    
        for(int i = 0; i < 32; i++) {
            bool ai = (a >> i) & 1;
            bool bi = (b >> i) & 1;
            bool bit = ai ^ bi ^ carry;
            res |= bit << i;
            carry = (ai + bi + carry) >= 2;
        }

        return res;
    }
};
