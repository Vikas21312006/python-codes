def maximum(num1,num2,num3):
    if (num1>num2):
        if(num1>num3):
            retrun num1:
        else:
            return num3
     else:
        if(num2>num3):
            retrun num2
        else:
            retrun num3

m = maximum(3,5,23)
print("The value of the maximum is" + str(m))