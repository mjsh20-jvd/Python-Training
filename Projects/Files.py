with open("Data.txt" , "w") as f:
    f.write ("Hello World !\n")
    f.write ("This is a Test File.")
with open("Data.txt","r") as f:
    content=f.read()
    print(content)
