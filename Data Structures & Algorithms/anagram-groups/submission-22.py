class Solution:
    # step 1 : questions? 
    #
    # step 2: plan and edge case?
    # We have a list and every index we must sort it. and then add it to the
    # dictionary. we check if its in dictionary if not make it
    # and the value would also be included.
    # basically the sorted word is key and value is the words that fit that 
    # word
    # then we have a dictionary with all the key and values
    # but we have to return a list that has list inside so we must transfer d
    # dictionary into that i need to figure out how
    # edge case what if list is empty lol
    # i can never think of these and just do autopilot what if list is empty 
    # not sure how exactly to think about this
    # code
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #sorted word --> word
        dictionary = {}
        for word in strs:
            # sorted outputs a list lol
            #print(f"word: {word}")
            sorted_word_list = sorted(word)
            #print(f"sorted_word_list: {sorted_word_list}")
        
            sorted_word_string = "".join(sorted_word_list)
                
            #print(f"sorted_word_string: {sorted_word_string}")
            if sorted_word_string not in dictionary:
                # does the value just become a list and word is the first 
                # index? or do i have to explicityly make it a list
                dictionary[sorted_word_string] = [word]
            else:
                # i bel
                dictionary[sorted_word_string].append(word)
        
        return list(dictionary.values())
        



        