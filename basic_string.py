# st = 'hello'
# for i in st:
#     uc = ord(i) - 32
#     print(chr(uc+1))


#WAP to display the largest among two given a and b without direct comparison


# string method
# 1. Count(ptr, start=0, end=len): Count the occurance 
# st = 'hello world'
# out = st.count('l')
# print(out)


# # WAP to count the frequency of a given character in a given string
# st = 'banana'
# reg = ' '
# for ch in st:
#     if ch not in reg:
#       print(f'{ch}: {st.count(ch)}')
#       reg += ch


# WAP to find the duplicates items in a given string
# st = 'banana'
# c = ''
# for i in st:
#    if st.count(i)>1:
#       if i not in c:
#          c += i
# for i in c:
#    print(i)


# indexing : get the element at position
# Reverse indexing
# st = 'python'
# out = st[3]
# print(out) #h


# 2. Index: Return the index value of given pattern in 
# st = 'python programming'
# out = st.index('m')
# print(out) #13


# 3. rindex: 
# st = 'python programming op'
# out = st.rindex('o')
# print(out)


# 4. find() 
# st = 'python programming op'
# out = st.find('B')
# print(out)


# 5. rfind
# st = "hello programming"
# out = st.rfind('o')
# print(out)

# WAP to find all index of the given character in a given string
# st = 'python programming op'
# ch = 'o'
# c = st.count(ch)
# b = 0
# for i in range(c):
#     a = st.find(ch, b)
#     b += a
#     print(a)

# Slicing Range
# st = 'abcdefg'
# out = st[7::-2]
# print(repr(out))

# String operation
# st1 = 'hello'
# st2 = 'world'
# out = st1 + st2
# print(out)

# st = 'hello'
# out = st * 5
# print(repr(out))

# st1 = 'abcd'
# st2 = 'ABCD'
# out = st1 == st2
# print(out)

# in, not in
# st = 'hello'
# out = 'heo' in st
# print(out)

# Methods in string which returns string
# 1. center()/ljust()/rjust()/zfill()
# st = "hello"
# out = st.center(8, '*')
# print(out)

# st = "hello"
# out = st.ljust(8, '*')
# print(out)

# st = "hello"
# out = st.rjust(10, '*')
# print(out)

# st = "9121454545"
# out = st.zfill(20)
# print(out)

# # 2. capitlize()/title()/upper()/lower()/casefold()/.....etc
# st = '23hello pyThon prOgraMming'
# out = st.capitalize()
# print(out)

# st = 'hello pyThon prOgraMming @#$%^%$'
# out = st.title()
# print(out)

# st = 'hello pyThon prOgraMming'
# out = st.upper()
# print(out)

# st = 'hello pyThon prOgraMming'
# out = st.lower()
# print(out)

# st = 'hello pyThon prOgraMming'
# out = st.casefold()
# print(out)
#example of casefold
# user_db = 'mayank'
# user_data = input('Enter the name: ')
# if user_db == user_data.casefold():
#     print('Successfully Login')
# else:
#     print('Invalid')

# 3. Strip()/lstrip()/rstrip()
# st = "\l\nhello   world    \n"
# out = st.strip()
# print(repr(out))

# st = "\l\nhel  lo       world    \fg"
# out = st.lstrip()
# print(repr(out))

# st = "\l\    nhello    world   "
# out = st.rstrip()
# print(repr(out))

# 4. Split
# st = "hello python   programming"
# out = st.split(' ')
# print(out)

# a, b, *c = 23,56,778,78
# print(f'{a=}')
# print(f'{b=}')
# print(f'{c=}')

# a, b = input().split()
# a = int(a)
# b = int(b)
# print(a+b)
