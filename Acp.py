file_read = open('Text.acp .txt', 'r')
print("File in read mode")
print(file_read.read())
file_read.close()

file_write = open('Text.acp .txt', 'w')
file_write.write("File in write mode .....")
file_write.write("Hi! I'm THEGODARJUN42 I am 9 years old")
file_write.close

file_append = open('Text.acp .txt', 'a')
file_append.write("\n File in append mode")
file_append.write("Hi! I'm THEGODARJUN42 I am 9 years old")
file_append.close