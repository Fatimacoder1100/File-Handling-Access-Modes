#open a file in read mode
file_read = open('Codingal.txt', 'r')
print("File in read mode - ")
print(file_read.read())
file_read.close()

#open a file in write mode
file_write = open('Codingal.txt', 'w')
#write in the file
file_write.write("File in write mode - ")
file_write.write("\nHi! I am writing in write mode.")
file_write.close()

#open the file in append mode
file_append = open('Codingal.txt', 'a')
#append in the file
file_append.write('\n File in append mode - ')
file_append.write('Hi! I am appending in append mode.')
file_append.close()