str=input("enter the string:")
str.casefold()
for i in range(len(str)):
    if(str[i]=="0"):
        str[i]=str[i].replace("0","")
        break
    elif(str[i]=="1"):
        str[i]=str[i].replace("1","")
        break
    elif (str[i]=="2"):
        str[i]=str[i].replace("2","")
        break
    elif (str[i] =="3"):
        str[i]=str[i].replace("3","")
        break
    elif (str[i] =="4"):
        str[i]=str[i].replace("4","")
        break
    elif (str[i] =="5"):
        str[i]=str[i].replace("5","")
        break
    elif (str[i] =="6"):
        str[i]=str[i].replace("6","")
        break
    elif (str[i] =="7"):
        str[i]=str[i].replace("7","")
        break
    elif (str[i] =="8"):
        str[i]=str[i].replace("8","")
        break
    elif (str[i] =="9"):
        str[i]=str[i].replace("9","")
        break
    elif (str[i] == "."):
        str[i]=str[i].replace(".","")
        break
    elif (str[i] == ","):
        str[i]=str[i].replace(",","")
        break
    elif (str[i] == ":"):
        str[i]=str[i].replace(":","")
        break
    elif (str[i] == "?"):
        str[i]=str[i].replace("?","")
        break
    elif (str[i] == "!"):
        str[i]=str[i].replace("!", "")
        break
print(str)