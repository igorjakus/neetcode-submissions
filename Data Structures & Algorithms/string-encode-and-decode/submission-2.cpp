class Solution {
public:

    string encode(vector<string>& strs) {
        string encoded = "";
        for(const auto& str : strs) {
            encoded += to_string(str.size()) + "#" + str;
        }
        return encoded;
    }

    vector<string> decode(string s) {
        vector<string> res;
        int i = 0;

        while (i < s.size()) {
            int j = i;
            int num = 0;
            
            while (s[j] != '#') {
                num = 10 * num + (s[j] - '0');
                j++;
            }
            i = j + 1;
            string str = "";
            for(int k = i; k < i + num; k++) {
                str += s[k];
            }
            res.push_back(str);
            i += num;
        }
        return res;
    }
};
