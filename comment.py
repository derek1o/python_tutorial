slice = "01.presentation.pdf" 
work = slice[-2:] # removes the last 4 using negative index.
print(work)
work1 = work.split(".") # spilts in 2 seperate quotes and seperates them using full stop.
print(work1)
first,last = "Derek","Ugochukwu" # Puts Derek and Ugochukwu in 2 different variables
list_number,filename = work1 # puts 01 , presentation in 2 different variables
container = filename.upper() # uppercases presentation
print(container)
container1 = filename[::-1] # flips the words backwards
container2 = container1[0:-1] # removes the last word that you spilted
print(container2)

