# create a dic from two list
l1 ={"Name","Age","Birth place"}
l2={"vikas","18","Gonda"}
l3={}
for key in l1:
    for value in l2:
        l3[key]=value
print(l3)