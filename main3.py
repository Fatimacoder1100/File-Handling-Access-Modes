#open a file and read its contents
file = open('Codingal.txt', 'r')
counter = 0

#reading from file line by line
Content = file.read()
#splitting content into lines 
#and storing them in a list
lines = Content.split('\n')

for i in lines:
    if i:
        counter += 1

print("This is the number of lines in the file ")
print(counter)