class Solution:
    def hammingWeight(self, n: int) -> int:

        #return bin(n).count('1')



        count = 0 
        for i in range(32):
            mask = (1 << i)
            
            if (n & mask) != 0:
                count += 1

        return count

