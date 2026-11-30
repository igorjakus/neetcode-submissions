class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char> closeBracket = {
            {'(', ')'}, 
            {'{', '}'},
            {'[', ']'}
        };

        stack<char> stack;
        for(auto c : s) {
            if(c == ')' || c == '}' || c == ']') {
                if (stack.empty() || stack.top() != c) {
                    return false;
                }
                stack.pop();
            }
            else {
                stack.push(closeBracket[c]);
            }
        }
        return stack.empty();
    }
};
