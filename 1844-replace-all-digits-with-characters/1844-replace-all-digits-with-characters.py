class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        
        for i in range(1, len(chars), 2):
            shift_amount = int(chars[i])
            chars[i] = chr(ord(chars[i - 1]) + shift_amount)
            
        return "".join(chars)