class Solution:
    def decodeString(self, s: str) -> str:
        string_stack = []
        count_stack = []
        cur = ""
        num = 0

        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            
            elif c == "[":
                string_stack.append(cur)
                count_stack.append(num)
                num = 0
                cur = ""

            elif c == "]":
                cur = string_stack.pop() + cur * count_stack.pop()

            else:
                cur += c

        return cur
