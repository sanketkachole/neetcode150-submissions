class Solution:
    def longestPalindrome(self, s: str) -> str:
        # max_pali = 0 
        # start = 0
        # end = 0

        # for char in range(0, len(s)):
        #     i = char
        #     j = char
        #     while i >= 0 and j < len(s) and s[i] == s[j]:
        #         pali_len = j - i + 1
        #         if pali_len > max_pali:
        #             max_pali = pali_len
        #             start = i
        #             end = j	
        #         i -= 1
        #         j += 1
                
        #     i = char
        #     j = char + 1
        #     while i >= 0 and j < len(s) and s[i] == s[j]:
        #         pali_len = j - i + 1
        #         if pali_len > max_pali:
        #             max_pali = pali_len
        #             start = i 
        #             end = j	
        #         i -= 1
        #         j += 1
                
        # return s[start:end + 1]	


        max_pali = 0

        for char in range(len(s)):
            # odd		
            i = char
            j = char		
            while i >= 0 and j < len(s) and s[i] == s[j]:
                pali_len = j - i + 1
                if pali_len > max_pali:
                    max_pali = pali_len
                    start = i
                    end = j
                i -= 1
                j += 1

            # even
            i = char
            j = char + 1
            while i >= 0 and j < len(s) and s[i] == s[j]:
                pali_len = j - i + 1
                if pali_len > max_pali:
                    max_pali = pali_len
                    start = i
                    end = j
                i -= 1
                j += 1
        return s[start:end + 1]


