class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size() != t.size()) return false;
        
        unordered_map<char, int> counterS;
        for(const auto& c : s) {
            counterS[c]++;
        }

        unordered_map<char, int> counterT;
        for(const auto& c : t) {
            counterT[c]++;
        }

        for(const auto& pair : counterS) {
            if(counterT[pair.first] != pair.second) {
                return false;
            }
        }
        return true;
    }
};
