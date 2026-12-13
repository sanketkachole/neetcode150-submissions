class Solution:
    def countSubstrings(self, s: str) -> int:
        # pali_len_odd = 0
        # pali_len_evn = 0
        # for char_idx in range(len(s)):
        #     i = char_idx
        #     j = char_idx
        #     while i >= 0 and j < len(s) and s[i] == s[j]:
        #         pali_len_odd += 1
        #         i -= 1
        #         j += 1
                
        #     i = char_idx
        #     j = char_idx + 1
        #     while i >= 0 and j < len(s) and s[i] == s[j]:
        #         pali_len_evn += 1
        #         i -= 1
        #         j += 1
        # return pali_len_evn + pali_len_odd



		
        num_substrs = 0
        for char in range(len(s)):
            i = char
            j = char
            
            # Odd
            while i >= 0 and j < len(s) and s[i] == s[j]:
                num_substrs += 1
                
                i -= 1 
                j += 1
            
            # Even
            i = char
            j = char + 1
            while i >= 0 and j < len(s) and s[i] == s[j]:
                num_substrs += 1
                i -= 1
                j += 1
        return num_substrs
