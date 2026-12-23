class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        sum=numOnes
        if k<=numOnes:
            return k
        elif k<=numZeros+numOnes:
            return numOnes
        else:
            a=k-(numOnes+numZeros)
            for i in range(a):
                sum-=1
            return sum
