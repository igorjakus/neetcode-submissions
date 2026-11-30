class MinStack {
private:
    stack<int> val_stack;
    stack<int> min_stack;
public:
    void push(int val) {
        if(val_stack.empty()) {
            val_stack.push(val);
            min_stack.push(val);
        }
        else {
            val_stack.push(val);
            min_stack.push(min(val, min_stack.top()));
        }
    }
    
    void pop() {
        val_stack.pop();
        min_stack.pop();
    }
    
    int top() {
        return val_stack.top();
    }
    
    int getMin() {
        return min_stack.top();
    }
};
