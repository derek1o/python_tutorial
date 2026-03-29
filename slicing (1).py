

slice = "Derek ugochukwu"
slice1 = slice[6:9] # slices the positioning u didnt choose
# [start:stop:jump] #
print(slice1)
jump = slice[0:15:2] # jump the name by 2
print(jump)
jump = slice[::2]
index = slice[-10:] # slices the positioning u didnt choose using -index
index1 = slice[::-1] # puts the wording back words
print(index)
print(index1)

slice = "01.presentation.pdf"
print(slice[-4:])

slice = "01.presentation.pdf" 
work = slice[:-4]
print(work)
work1 = work.split(".")
print(work1)
first,last = "Derek","Ugochukwu"
print(first,last)
list_number,filename = work1
print(list_number,filename)
container = filename.upper()
print(container)
container1 = filename[::-1]
print(container1)
container2 = container1[0:-1]
print(container2)