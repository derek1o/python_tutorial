string = "My Name is Mr Nuel, any my name is Derek"
outputslice = string[::2] # jumps the word twice
print(outputslice)

code = "My Name is Derek"
codeoutput = code[:3] # get the first 4 letters using negative index
print(codeoutput)

code1 = "My Name is Amarachi"
code1output = code1[-4:] # gets the last 4 letters using negative index
print(code1output)

# combine all of the variables
code2 = outputslice+codeoutput+code1output 
print(code2)
# upper case it
code3 = code2.upper()
# reverses the words
do = code2[::-1] 
# remove the last letter
do1 = code2[:-1]
print(do)
print(code3)
print(do1)