class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = 0
        cand2 = 0
        count1 = 0
        count2 = 0
        req_len = len(nums)//3
        result = []

        for num in nums:
            if count1 !=0 and num == cand1:
                count1 +=1
            elif count2 !=0 and num == cand2:
                count2 +=1
            elif count1 == 0 : 
                cand1 = num
                count1 +=1
            elif count2 == 0 :
                cand2 = num
                count2 +=1
            else:
                count1 -=1
                count2 -=1

        freq1 = 0
        freq2 = 0
        for num in nums:
            if num == cand1:
                freq1 +=1
            elif num == cand2:
                freq2 +=1
        if freq1 > req_len:
            result.append(cand1)
        if freq2 > req_len:
            result.append(cand2)
        return result



