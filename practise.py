def cut_numbers(set : list[int] , ratio : float ) -> tuple[list[int],list[int]] :
    portion = int(len(set)*ratio)

    return set[:portion],set[portion:]

nums1 , nums2 = cut_numbers([1,2,3,4,5,6],0.5)

print(nums1)
print(nums2)
