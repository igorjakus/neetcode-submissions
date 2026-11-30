class Solution {
public:
    bool lemonadeChange(vector<int>& bills) {
        /* always its better to give higher valued bill if possible
        then we leave lower valued bills for later */
        int fives = 0, tens = 0, twenties = 0;

        for (int bill: bills) {
            if(bill == 20) {
                twenties += 1;
                // hand him/her $15
                if (tens >= 1 && fives >= 1) {
                    tens -= 1;
                    fives -= 1;
                } else if (fives >= 3) {
                    fives -= 3;
                } else {
                    return false;
                }
            }

            else if(bill == 10) {
                tens += 1;
                // hand him/her $5
                if(fives >= 1) {
                    fives -= 1;
                } else {
                    return false;
                }
            }

            else if(bill == 5) {
                fives += 1;
            }
        }
        return true;
    }
};