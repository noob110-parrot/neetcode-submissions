class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = []
        endprod = 1
        zero_count = nums.count(0)

        for num in nums:
            if num != 0:
                endprod *= num

        for num in nums:
            if zero_count > 1:
                product.append(0)
            elif zero_count == 1:
                if num == 0:
                    product.append(endprod)
                else:
                    product.append(0)
            else:
                product.append(endprod // num)

        return product

            

        