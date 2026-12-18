class Solution(object):
    def countBits(self, n):
        arr = [0] * (n+1)
        for i in range(1,n+1):
            if i%2 == 0:
                arr[i] = (arr[i//2])
            else:
                arr[i] = (arr[i//2] + 1)
        return arr


