a = float(input('Enter first number ='))
b = float(input('Enteer a secound number ='))
print("a =", a)
print("b =", b)
rec = input("Enter your choice add , sub , mul , div , mod =")
if rec == "add":
    ans1 = a + b
    print("Addition of two number is : ", ans1)
elif rec == "sub":
    ans2 = a-b
    print('Subtraction of two number is :', ans2)
elif rec == "mul":
    ans3 = a*b
    print('Multiplication of two number is :', ans3)
elif rec == "div":
    ans4 = a/b
    print('Division of two number is :', ans4)
elif rec == "mod":
    ans5 = a % b
    print('Modulse of two number is :', ans5)
else:
    print("Wrong choice\n")
input(print("press any key ..."))
print('\nThere is all the choice\n')
ans1 = a + b
print("Addition of two number is : ", ans1)
ans2 = a - b
print('Subtraction of two number is :', ans2)
ans3 = a*b
print('Multiplication of two number is :', ans3)
ans4 = a/b
print('Division of two number is :', ans4)
ans5 = a % b
print('Modulse of two number is :', ans5)
input(print("press any key to exit"))
