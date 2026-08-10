#file handling
#write()
'''a=open("manohar.txt","w")
a.write("codegnan")
a.close()'''

'''a=open("manohar.txt","w")
a.write("python full stack")
a.close()'''


#append()
'''a=open("manohar.txt","w")
a.write("\tdata science")
a.close()'''


'''a=open("manohar.txt","w")
a.write(input("data"))
a.close()'''


'''a=open("manohar.txt","w")
b=input("data")
a.write(b)
a.close()'''


'''#read()
a=open("manohar.txt")
#print(a.read())#it will display entire content
#print(a.readlines())#it will display first line
#print(a.readlines())#it will display in first line
#print(a.read(8))#it will display no.of characters'''


#writelines()#it makes every object side by side
'''a=open("chinnu.txt","w")
b=["manohar","bindu","uma","divya","trinad"]
a.writelines("\n".join(b))
a.close()

a=open("sample.py")
print(a.read())'''


a=open("C:/Users/Manohar/OneDrive/Desktop/pfs_37/error handling.py")
print(a.read())
