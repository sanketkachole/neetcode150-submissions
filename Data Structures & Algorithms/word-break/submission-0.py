class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        # recursive function and its base case
        def dfs(i):
            
            if i == len(s):
                return True
            
            if i in memo:
                return memo[i]
            
            for word in wordDict:
                if s[i : i+len(word)] == word:
                    if dfs(i+len(word)):
                        memo[i] = True
                        return True
                    
            memo[i] = False
            return False
            
        # final return 
        return dfs(0)