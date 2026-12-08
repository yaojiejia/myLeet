class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m = {}
        s = []

        for num in nums2:
            while s and s[-1] < num:
                m[s.pop()] = num
            s.append(num)

        res = []

        for num in nums1:
            if num in m:
                res.append(m[num])
            else:
                res.append(-1)

        return res