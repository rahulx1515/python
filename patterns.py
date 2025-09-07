# 1. linear triangle

# Expression (i) : for all forward triangle
# rows = 5
# for i in range(1, rows + 1):
#     for j in range(i):
#         print('*', end='')
#     print()

'''
Output:
*
**
***
****
*****
'''

# rows = 6
# for i in range (1, rows + 1):
#     for j in range (rows-i):
#         print(' ', end='')
#     for j in range (i):
#         print('*', end='')
#     print()

'''
Output:
      *
     **
    ***
   ****
  *****
'''


# 2. backward triangle

# # Expression for backward triangle (rows-i+1)
# rows = 5
# for i in range (1, rows + 1):
#     for j in range(rows-i+1):
#         print('*', end='')
#     print()

'''
Output:
*****
****
***
**
*
'''
# rows = 5
# for i in range(rows):
#     for j in range(i + 1):
#        print('', end=' ')
#     for j in range(i, rows):
#        print('*', end='')
#     print()

'''
Output:
   *****
    ****
     ***
      **
       *
'''


# rows = 6
# for i in range(1, rows + 1):
#     for j in range(rows-i):
#         print(' ', end='')
#     for j in range(i):
#         print('*', end='')
#     for j in range(i-1):
#         print('*', end='')
#     print()

'''
Output:
        *
       ***
      *****
     *******
    *********
   ***********
'''

# rows = 6
# for i in range(1, rows + 1):
#     for j in range(rows-i):
#         print(' ', end='')
#     for j in range(2*i-1):
#         if j == 0 or j == 2 * i - 2 or i == rows//2+1:
#            print('*', end='')
#         else:
#             print(' ', end='')
#     print()

'''
Output:
        *
       * *
      *   *
     *******  
    *       *
   *         *     
'''

# rows = 4
# ch = 1
# for i in range(1, rows + 1):
#     for j in range(i):
#         print(ch, end=' ')
#         ch += 1
#     print()
''''
Output:
1 
2 3 
4 5 6 
7 8 9 10
'''