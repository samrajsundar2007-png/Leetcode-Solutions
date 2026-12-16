class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result = []
        depth = 0
        
        for char in s:
            if char == '(':
                # If depth > 0, this '(' is inside a primitive string (not the outer opening one)
                if depth > 0:
                    result.append(char)
                depth += 1
            else:  # char == ')'
                depth -= 1
                # If depth > 0 after decrementing, this ')' is not the outer closing one
                if depth > 0:
                    result.append(char)
                    
        return "".join(result)