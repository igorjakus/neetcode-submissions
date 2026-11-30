class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def read_number(self, s: str, start: int) -> tuple:
        """Returns the number from encoded string and position of first proper character"""
        number = 0
        for i in range(start, len(s)):
            if s[i] == "#":
                return number, i + 1
            number = 10 * number + int(s[i])
        return number, len(str)

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        while i < len(s):
            number, i = self.read_number(s, i)
            string = "".join(s[j] for j in range(i, i + number))
            res.append(string)
            i += number 
        return res
        
