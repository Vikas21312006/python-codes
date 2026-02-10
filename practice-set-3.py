# name=input("Enter your name")
# print("Good Afternoon,"+name)
letter='''dear <|Name|>,
You are selected!

Date:<|DATE|>
'''
name=input("Enter Your Name\n")
date=input("Enter date\n")
letter=letter.replace("<|NAME|>",name)
letter=letter.replace("<|DATE|>",date)
print(letter)
