story = "harry is good.\n he is great"
print(story)
letter = '''Dear <|NAME|>,
Greating from google coding house.I am happy to tell you about your selection
you are selected!
Have a great day ahead!
thanks and regard
date:= <|DATE|>
'''
name = input("Enter your name\n")
date = input("Enter Date\n")
letter = letter.replace ("<|NAME|>", name)
letter = letter.replace ("<|DATE|>",date)
print(letter)
# double space
st = "This is a string with double  space"

#st = st.replace ("  "," ")
print(st)