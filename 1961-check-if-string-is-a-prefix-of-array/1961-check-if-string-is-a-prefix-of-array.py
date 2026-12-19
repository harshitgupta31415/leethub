class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        a = ''
        if not s.startswith(words[0]):
            return False

    
        for i in words:   
            a += i
            if a == s:
                return True              
        return False 