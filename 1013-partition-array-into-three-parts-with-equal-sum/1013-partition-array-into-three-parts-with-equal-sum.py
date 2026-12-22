class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        if sum(arr)%3!=0:
            return False
        avg_sum=sum(arr)//3
        count=0
        a=0
        for i in range(len(arr)-1):
            count+=arr[i]
            if count==avg_sum:
                a+=1
                count=0
                if a==2:
                    return True

        return False
