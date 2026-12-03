class Solution:
    def romanToInt(self, s: str) -> int:
               
        
        letters_dict = { 'M':1000, 'D':500, 'C':100, 'L':50, 'X':10, 'V':5, 'I':1}
        result = 0
        n = len(s)
        for i in range(0,n):
            if i < n-1 and letters_dict[s[i]] < letters_dict[s[i+1]]:
                result -=letters_dict[s[i]]
            else:
                result += letters_dict[s[i]]  
        return result          

        