class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []

        for i in range(0, n+1):
            count = 0
            for j in range(i):
                mask = (1 << j)
                if (i & mask) != 0:
                    count += 1
                
            output.append(count)
        return output
            