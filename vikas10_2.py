'''a={"Apple", "Banana", "Apple", "Kiwi"}
b = {"tarbuj","santra","Angoor"}
#c=a.union(b)
#print(c)
a.discard("Grapes")
print(a)
a.clear()
print(a)
v= {1,2,3,4,5}
s={1,6,7,2}
#m=v.union(s)
#print(m)
f=v.intersection(s)
print(f)
#dictionary
a ={"Model":'Alto k10',"Year":2006}
print(a)
print(type(a))
print(a.get("Model"))
print(a["Model"])
a["color"]= "White"
print(a)
a["Model"]="800"
print(a)
for i in a:
    print(i)
print(a.pop("Year"))
#nested dictionary,dictionary with in dictionary
x = {"child": {"Name":'vikas',"age":18},"child2":{"Name":'Manish',"class":12}}
print(x)'''
# create a dic from two list
l1 ={"Name","Age","Birth place"}
l2={"vikas","18","Gonda"}
l3={}
for key in l1:
    for value in l2:
        l3[key]=value
print(l3)