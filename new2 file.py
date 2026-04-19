file_read=open("myfile.txt",'r')
print("file in read mode")
print(file_read.read())
file_read.close()

file_write=open("myfile.txt",'w')
file_write.write("hi there! you are doing great!")
file_write.write("hi there! you are doing great!")
file_write.close()

file_write=open("myfile.txt",'a')
file_write.write("8:20")
file_write.write("!18:14")
file_write.close()

file_read=open("myfile.txt",'r')
print("file in read mode")
print(file_read.read())
file_read.close()