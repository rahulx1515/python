# r, c = list(map(int, input().split()))
# M = []
# for i in range(r):
#     list = list(map(int, input().split()))
#     M.append(list)
# for i in M:
#     print(*i, sep='')


# r, c = list(map(int, input().split()))
# raw_list = list(map(int, input().split()))

# M = []
# tmp = []
# count = 0
# for i in raw_list:
#     tmp.append(i)
#     count += 1
#     if count == c:
#         M.append(tmp)
#         tmp = []
#         count = 0
# for i in M:
#     print(*i, sep='\t')