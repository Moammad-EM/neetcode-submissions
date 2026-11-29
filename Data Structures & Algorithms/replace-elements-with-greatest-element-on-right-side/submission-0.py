class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            if i +1 > len(arr) -1 :
                break
            arr[i] = max(arr[i + 1:])
        arr[len(arr) - 1] = -1
        return arr