class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        '''

        [1,2,4,6]

        [48, 24, 12, 8]




        [1,2,4,6]

        front = [1, 2, 8, 48]

        back = [48, 48, 24, 6]

        output[i] = front[i-1] * back[i+1]


        
        return an array output which is the same size as nums
        '''

        front = []
        for num in nums:
            if not front:
                front.append(num)
                continue
            front.append(front[-1] * num)

        back = []
        for num in reversed(nums):
            if not back:
                back.append(num)
                continue
            back.append(back[-1] * num)

        back = list(reversed(back))


        output = [0] * len(nums)
        for i, _ in enumerate(nums):
            # i = 0

            if i == 0:
                output[i] = back[i+1]
            elif i == len(nums) -1:
                output[i] = front[i-1]
            else:
                output[i] = back[i+1] * front[i-1]

        return output


        