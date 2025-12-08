# # a=[76,24,"apple"]
# # print(a[0])
# # print(a[1])
# # print(a[2])

# my_list=[98,94,39,49,57]

# # print(my_list[:4])
# # print(my_list[: : -1])
# # print(min(my_list))
# # print(sum(my_list))
# # print(sorted(my_list))
# # print(sorted(my_list,reverse=True))
# # my_list.append(100)
# # print(my_list)
# # list1=[1,2,3,4,5]
# # list2=[6,7,8,9,0]
# # list1.extend(list2)                                           
# # print(list1)

# my_list.sort(reverse=True)
# # print(my_list)
# # my_list.pop(3)
# # print(my_list)
# # my_list.remove(98)
# # print(my_list)


# my_dict={"hp":"shimla","up":"lucknou"}
# print(my_dict["hp"])
# print(my_dict["up"])

# print(list(my_dict.keys()))
# print(list(my_dict.values()))
# print(list(my_dict.items()))
# print(my_dict.get("hp"))
# print(my_dict.get("age","age is not found"))
# my_dict.update({"age":20})
# print(my_dict)
# my_dict.update({"up":"varansi"})
# print(my_dict)
# # my_dict.update({"shimla":"up"})
# print(my_dict)

# age = int(input("enter your age:"))
# if age>60:
#     print("you are too old for marry")
# elif age<18:
#     print("you are too young too marry")
# else:
#     print("we will find a perfect match for you")

    
# my_sub="python"
# for i in my_sub:
#     print(i)
    
# for i in range (0,6,1):
#     print(i)
# for i in range(0,6):
#     print(i)
# for i in range (6):
#     print(i)

# my_list=[89,90,67,54,23]
# for i in my_list:
#     print(i)

# i=0
# while i<5:
#     # print(i)
#     i+=1
#     if i ==3:
#         continue
#         print(i)
#     else:
#         print(i)
        
# print(i+2)

# print(eval(input("enter the expression:")))




# def add():
#     a=int(input("enter frist number:"))
#     b=int(input("enter second number:"))
#     # print(a+b)
#     return a+b
# print(add())

# def calculation(a,b):
#     print("addition",a+b)
#     print("subtraction",a-b)
#     print("multiplication",a*b)
#     print("division",a/b)
#     return "calculatin is complete"
# print(calculation(5,6))

# def area_perimeter(width=4,height=8):
#     area=width*height
#     perimeter=2*(width+height)
#     return "area is",area ,"and perimeter is",perimeter

# def interest(p,r,t):
#     i=(p*r*t)/100
#     return i
# print(interest(10,1000,2))
# print(interest(p=1000,r=10,t=2))

# def test(*args):
#     print(args)
#     print(len(args))
#     print(type(args))
# test(2,3,4,5)

# def sum_number(*args):
#     sum=0
#     for num in args:
#         sum+=num
#         # return sum
#     print(sum)

    

# sum_number(1,2,3,4,5)

# def test(**kwarg):
#     print(kwarg)
#     print(len(kwarg))
#     print(type(kwarg))
# test(a=10,b=20)

# def pass_student(**kwargs):
#     pass_student_list=[]
#     for name,marks in kwargs.items():
#         if marks>35:
#             pass_student_list.append(name)
#     # return pass_student_list
#     print(pass_student_list)
# pass_student(a=36,b=40,c=10,d=50)

# a=[1,2,3]
# b=[1,2,3]
# if a is b :
#     print("same")
# else:
#     print("different")

# a=[1,2,3,4,5]
# a.pop(3)
# print(a)