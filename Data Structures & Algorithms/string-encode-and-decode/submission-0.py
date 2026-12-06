class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            count = len(word)
            join = f"{count}" + "#"
            encoded_string += join
            encoded_string += word
        print(encoded_string)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            # the end number is excluded
            # the first number is included
            number = int(s[i:j])
            start = j + 1
            end = start + number
            word = s[start:end]
            output.append(word)
            i = end
        return output




            

        

