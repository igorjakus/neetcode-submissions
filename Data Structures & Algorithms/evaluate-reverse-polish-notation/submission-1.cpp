class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        stack<int> stack;
        for(auto token : tokens) {
            if(token == "+" || token == "-" || token == "*" || token == "/") {
                int y = stack.top(); stack.pop();
                int x = stack.top(); stack.pop();
                if(token == "+") stack.push(x + y);
                if(token == "-") stack.push(x - y);
                if(token == "*") stack.push(x * y);
                if(token == "/") stack.push(x / y);
            }
            else {
                stack.push(stoi(token));
            }
        }
        return stack.top();
    }
};