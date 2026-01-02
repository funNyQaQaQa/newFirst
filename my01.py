# # print("Hello, world!")
# # text = 'hello world';
# # print(text)

# # text = "hello world";
# # print(text) 

# # name = '郝云龙'
# # year = 2024
# # tel = 18911260838
# # web = '我的名字是%s, 今年是%d年, 我的电话号码是%d' % (name, year, tel)
# # print(web)

# # num11 = 3456.1415926
# # # print('保留两位小数: %.3f' % num11)
# # print('保留两位小数: %20.7f' % num11)
# # # print('保留两位小数: %.4d' % num11)

# # name = '郝云龙'
# # type(name)  
# # print(type(name))

# # int(333)

# # a = int(333)
# # print(type(a)) 



# # name = '我的名字是郝云龙'
# # print(name[0])
# # print(name[1])
# # print(4//3)

# # a = 1
# # b = 2
# # c = b ** b ** 2
# # print(c)

# # c = 16 // 2
# # print(c)

# # age = 18
# # if age >= 18:
# #     print("你已经成年了")
# # else:
# #     print("你还未成年")
    



# # i = 10
# # for j in range(1, i):
# #     print(j)
    
# # for k in range(5):
# #     print(k)
    
# # for m in range(2, 10, 2):
# #     print(m)    
# # for n in range(10, 0, -1):
# #     print(n)

# # for i in range(1, 6):
# #     print("Hello, world!")
# #     for j in range(1, 6):
# #         print(i, j)
# #         continue
# #         print("结束第%d次循环" % i)
        
# # # 函数的定义
# # def my_function():
# #     print("这是一个函数的例子")

# # def add(a, b):
# #     return a + b

# # ad = add(5, 3)

# # print("5 + 3 =", ad)

# # def say_hello(name):
# #     print("Hello, " + name + "!")
# #     return None

# # result = say_hello("郝云龙")
# # print("函数返回值:", result)

# # def return_values():
# #     return 1, 2, 3
# # x, y, z = return_values()
# # print("返回的值:", x, y, z)



# # def user_info(name, age, gender = '男'):
# #     print("Name: %s, Age: %d, Gender: %s" % (name, age, gender))

# # # user_info("郝云龙", 18, "男")
# # # user_info(age=20, name="李明", gender="女")

# # user_info("郝云龙", 18, 'aaaa')
# # # user_info(age=20, name="李明", gender="女")


# # def user_info(*args):
# #     for arg in args:
# #         type(arg)
# #         print("参数:", arg," 类型:", type(arg))
# # user_info("郝云龙", 18, "男", "北京")

# # def compute(a, b):
# #     return a + b

# # def test_func(a, b):
# #     result = compute(a, b)
# #     print("计算结果:", result)
# # test_func(5, 10)

# # lambda 函数
# # def test_func(lambda_func, a, b):
# #     result = lambda_func(a, b)
# #     print("计算结果:", result)
# # test_func(lambda x, y: x * y, 5, 10)    


# # lst = [1, 2, 3]
# # lst.append(4)
# # lst.extend([5,6])
# # print(lst[1:5])        # [2,3,4]
# # lst[0] = 100
#   # 迭代器
# # print(x for x in lst)
# # print(list(x for x in lst))  # 列表生成器
# # print([x*2 for x in lst])  # 列表推导


# # 列表常用功能
# # .append()  # 添加元素到列表末尾
# # .extend()  # 扩展列表
# # .insert()  # 在指定位置插入元素
# # .remove()  # 移除指定元素
# # .pop()     # 移除并返回指定位置的元素
# # .index()   # 查找元素索引
# # .count()   # 统计元素出现次数
# # .sort()    # 排序列表
# # .reverse() # 反转列表
# # len()      # 获取列表长度
# # list()     # 创建列表
# # sum()      # 计算列表元素和
# # max()      # 获取列表最大值
# # min()      # 获取列表最小值
# # sorted()   # 返回排序后的新列表
# # enumerate() # 枚举列表元素及其索引
# # map()      # 对列表元素应用函数
# # filter()   # 过滤列表元素
# # reduce()   # 累积计算列表元素
# # zip()      # 将多个列表打包成元组列表
# # 列表切片
# # lst[start:end:step]
# # print(lst)
# # # 列表生成器
# # squared = [x**2 for x in lst]   
# # print(squared)
# # # 列表推导
# # even_numbers = [x for x in lst if x % 2 == 0]
# # print(even_numbers)
# # # 列表循环
# # for item in lst:
# #     print(item)
# # # 列表嵌套
# # nested_list = [[1, 2], [3, 4], [5, 6]]
# # print(nested_list[1][0])  # 输出3
# # # 列表复制
# # copied_list = lst.copy()
# # print(copied_list)
# # # 列表清空
# # lst.clear()
# # print(lst)  
# # # 列表合并
# # list1 = [1, 2, 3]
# # list2 = [4, 5, 6]
# # merged_list = list1 + list2
# # print(merged_list)
# # # 列表查找
# # index_of_3 = merged_list.index(3)   
# # print(index_of_3)
# # # 列表统计
# # count_of_2 = merged_list.count(2)
# # print(count_of_2)
# # # 列表排序
# # merged_list.sort()
# # print(merged_list)
# # # 列表反转
# # merged_list.reverse()
# # print(merged_list)
# # # 列表长度
# # length_of_list = len(merged_list)

# # listArray = [[1,2,2],[4,5,6],[7,8,9]]
# # listArray2 = [1,2,3]

# # # array = np.array(listArray).flatten()
# # # array = np.concatenate(listArray)
# # # listArray2.extend([13,14,15])
# # # listArray2.extend([16,17,18])
# # # print(listArray2)

# # listArray.append([10,11,12])
# # # listArray.extend([16,17,18])
# # print("listArray:", listArray)
# # array = np.array(listArray).flatten()
# # print(array)



# # 元祖
# # t1 = (1, 2, '云龙', 4, 5,1)
# # index = t1.index('云龙')
# # print(index)

# # countName = t1.count('云龙')
# # print(countName)

# # lenT1 = len(t1)
# # print(lenT1)

# # for item in t1:
# #     print(item)

# # import numpy as np


# # str = 'eaaaebbbeccceddde'.split('e')
# # str2 = np.array(str).flatten() 
# # print(str2)

# # set集合
# # set1 = {1, 2, 3, 4, 5, 1, 2}
# # set2 = {4, 5, 6, 7, 8}
# # setUnion = set1.union(set2)      # 并集
# # print("并集:", setUnion)
# # for item in setUnion:
# #     print(item)
# # lenSet1 = len(set1)
# # print("set1长度:", lenSet1)


# student_scores = {
#         "Alice": {"语文": 85, "数学": 90, "英语": 78},
#         "Bob": {"语文": 88, "数学": 76, "英语": 95},
#         "Charlie": {"语文": 92, "数学": 89, "英语": 84}
# }

# for student, scores in student_scores.items():
#     total_score = sum(scores.values())
#     average_score = total_score / len(scores)
#     print(f"{student}的总分是{total_score}, 平均分是{average_score:.2f}")


# str='123456789'
# print(str[0:-1]) 







# sites = {
#      'Google', 'Taobao', 'dyf', 'Facebook', 'Zhihu', 'Baidu'}
# print(sites)   
# # 成员测试
# if 'dyf' in sites :
#     print('dyf在集合中')
# else :
#     print('dyf不在集合中')
# # set可以进行集合运算
# a = set('abracadabra')
# b = set('alacazam')
# print(a)
# print(b)
# print(a - b)     
# # print(a | b)     
# # print(a & b)     
# # print(a ^ b)     



dict = {
     }
dict['one'] = "1 - python教程"
dict[2]     = "2 - php教程"
tinydict = {
     'name': 'dyf','code':1, 'site': 'www.dyf.com'}
print (dict)
print (tinydict)
print('---------------------')
print (dict['one'])       
print (dict[2])           
print (tinydict)          
print (tinydict.keys())   
print (tinydict.values())

