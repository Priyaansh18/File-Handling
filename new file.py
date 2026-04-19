file=open("myfile.txt",'a')

file.write("hi there! you are doing great!")
file.close()

file=open("myfile.txt",'r')
print(file.read())
file.close()