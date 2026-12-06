class Solution:
    def isPalindrome(self, s: str) -> bool:
        
     
        s = s.lower()
        s = "".join(s.split())
        is_palindrome = True
        string = ""
        for letter in s:
            if letter.isalpha() or letter.isdigit():
                string += letter
        i = 0
        j = len(string) - 1
        while i <= j:
            if string[i] != string[j]:
                is_palindrome = False
            i += 1
            j -= 1
        return is_palindrome



        