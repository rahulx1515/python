# # for the mutability check
# # 1. item deletion
# st = [1, 5, 8]
# del st[0]
# print(st) # [5, 8]

# # 2. item assignment
# st = ['hello', 4, 9, 6]
# st[0] = 'H'
# print(st) # ['H', 4, 9, 6]

# Ques.
# if list is sorted in ascending display 1
# if list is unsorted display -1
# if list is sorted in desecending display 0
# ls = [300, 66, 8, 2]
# ds = ls.copy()
# ds.sort()
# if ls == ds:
#     print(1)
# elif ls == ds[::-1]:
#     print(0)
# else:
#     print(-1)

# Read the list from user
ls = list(map(int, input().split()))
print(ls)