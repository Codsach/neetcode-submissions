class Solution:
    def isPalindrome(self, s: str):
        clean = ""
        for c in s.lower():
            if c.isalnum():
                clean += c
        return clean == clean[::-1]
        
        
        