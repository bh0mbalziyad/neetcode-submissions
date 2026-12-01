class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        """
        --- post-recursion step ---

       left                    right          

        [n, n+1, n+2..]         [n, n+1, n+2..]
        ▼                       ▼             
        ▼                       ▼             
        ▼                       ▼             
        j                       k             

        main array
        [n, n+1, n+2]                         
        ▼                                    
        i                                     


        three pointers as above

        we take the minimum between left and right halves
        add that to the main array and increment the affected pointers by 1
        until they hit their respective bounds

        """

        def merge(arr: List[int], L: int, M: int, R: int):
            # init the left and right halves
            left, right = arr[L : M + 1], arr[M + 1 : R + 1]
            # the pointers for each array
            i, j, k = L, 0, 0

            # keep running while j and k are within bounds
            while j < len(left) and k < len(right):
                # swap in from left array
                if left[j] <= right[k]:
                    arr[i] = left[j]
                    j += 1
                # swap in from right array
                else:
                    arr[i] = right[k]
                    k += 1
                # increment main array pointer
                i += 1



            # at this point one of left OR right array
            # will still have items >= 1
            # we keep adding them to the main array

            while j < len(left):
                arr[i] = left[j]
                j += 1
                i += 1

            while k < len(right):
                arr[i] = right[k]
                k += 1
                i += 1

        def mergeSort(arr: List[int], l: int, r: int):
            # base case
            # there is no more halving todo
            if l == r:
                return

            # midpoint
            m = (l + r) // 2

            # sort left half
            mergeSort(arr, l, m)

            # sort right half
            mergeSort(arr, m + 1, r)


            # merge the two halves
            merge(arr, l, m, r)



        """
        main
        """
        mergeSort(nums, 0, len(nums) - 1)
        return nums
