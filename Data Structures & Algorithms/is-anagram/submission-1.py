class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # letter --> count
        dictionary = {}
        anagram = True;
        for char in s:
            if char not in dictionary:
                dictionary[char] = 1
            else:
                dictionary[char] += 1

        for char in t:
            if char not in dictionary:
                anagram = False
            else:
                dictionary[char] -= 1
        
        for char,count in dictionary.items():
            if count != 0:
                anagram = False
        
        return anagram
        