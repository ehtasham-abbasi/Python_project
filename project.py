

from datetime import datetime
import os
os.system('cls')



def searchRange(first_range,last_range):
    lst=formatingData()
    temp=[]
    for i in lst:
        for j in i:
            if i[2]>=first_range and i[2]<=last_range:
                temp.append(i)
                break
    print(temp)
def deleteRange(first_range,last_range):
    lst=formatingData()
    temp=[]
    
    for i in lst:
        for j in i:
            if i[2]>=first_range and i[2]<=last_range:
                temp.append(i)
                break
    print(temp)
    formatdeldata(first_range,last_range)
def formatdeldata(tem):
    head = "{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}\n".format(
        "ProductID", "Brand", "Price", "Stock", "Modle", "Varient", "Color")
    temp = ""
    for i in tem:
        for j in i:
            temp = temp + "{:15s}".format(str(j))
        temp = temp+"\n"
    print(temp)
    file  =  open("product.txt","w")
    file.write(head+temp)
    file.close()
    print("Poduct Deleted Sucessfully!!")
    
def deleteBrand(brand):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if brand !=i[1] :
                tem.append(i)
   
                
            break
    print(tem)
    formatdeldata(tem)
def deletePrice(price):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if price!=i[2] :
                tem.append(i)
            
    print(tem)   
    formatdeldata(tem)             
def deleteColor(color):          
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if color!=i[3] :
                tem.append(i)
    print(tem)
    formatdeldata(tem)
def deleteProductID(id):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if id !=i[0] :
                tem.append(i)
    print(tem)  
    formatdeldata(tem) 
def deleteStock(stock):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if stock !=i[3] :
        
                tem.append(i)
        
    print(tem)
    formatdeldata(tem)
def deleteModle(modle):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if modle !=i[4] :
                
            
                tem.append(i)
            
    print(tem)
    formatdeldata(tem)
def deleteVarient(stock):
    lst=formatingData()
    tem=[]
    for i in lst:
        for j in i:
            if stock !=i[5] :
                
                tem.append(i)
            
    print(tem)
    formatdeldata(tem)
def deleteProduct():
    print()
    print("press 1 for ProductID\npress 2 for Brand\npress 3 for Price\npress 4 for Stock\npress 5 for Modle\nPress 6 for Varient\nPress 7 for Color\nPress 8 for Range")
    choose = int(input("enter your choice:"))
    if(choose == 1):
        id=str(input("Enter ProductID:"))
        deleteProductID(id)
    if(choose == 2):
        brand=str(input("Enter Brand name:"))
        deleteBrand(brand)
    if(choose == 3):
        price=str(input("Enter Price :"))
        deletePrice(price)
    if(choose == 4):
        stock=str(input("Enter Stock:"))
        deleteStock(stock)
    if(choose == 5):
        modle=str(input("Enter Modle Name:"))
        deleteModle(modle)
    if(choose == 6):
        varient=str(input("Enter Varient:"))
        deleteVarient(varient)
    if(choose == 7):
        color=str(input("Enter Color:"))
        deleteColor(color)
    if (choose == 8):
        first_range=str(input("Enter First Price:"))
        last_range=str(input("Enter last Price:"))
        deleteRange(first_range,last_range)
def writeUpdateData(lst):
    # print(lst)
    pro = formatingData()
    print(pro)
    templst = pro
    for i in pro:
        for j in i:
            if j == lst[0]:
                templst[templst.index(i)] = lst
                break
    print(templst)
    head = "{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}\n".format(
        "ProductID", "Brand", "Price", "Stock", "Modle", "Varient", "Color")
    temp = ""
    for i in templst:
        for j in i:
            temp = temp + "{:15s}".format(str(j))
        temp = temp+"\n"
    print(temp)
    file  =  open("product.txt","w")
    file.write(head+temp)
    file.close()
    print("Update Sucessfully!!")
def searchByProductId(productid):
    productsearched = []
    lst = formatingData()
    for i in lst:
        for j in i:
            if(j == productid):
                productsearched = i
            break
    return productsearched
def updateColor(lst):
    print("The Brand stored is as",lst[6])
    choose = str(input("Press y for changing the existing Color."))
    if(choose == 'y' or choose == 'Y'):
        color = str(input("Enter new Color:"))
        lst[6] = color 
    writeUpdateData(lst) 
def updateVarient(lst):
    print("The Brand stored is as",lst[5])
    choose = str(input("Press y for changing the existing Varient"))
    if(choose == 'y' or choose == 'Y'):
        varient = str(input("Enter new Varient:"))
        lst[5] = varient
    writeUpdateData(lst) 
def updateModle(lst):
    print("The Brand stored is as",lst[4])
    choose = str(input("Press y for changing the existing Modle."))
    if(choose == 'y' or choose == 'Y'):
        model = str(input("Enter new Modle:"))
        lst[4] = model
    writeUpdateData(lst) 
def updateStock(lst):
    print("The Brand stored is as",lst[3])
    choose = str(input("Press y for changing the existing Stock."))
    if(choose == 'y' or choose == 'Y'):
        price = str(input("Enter new Stock:"))
        lst[3] = price
    writeUpdateData(lst)   
def updatePrice(lst):
    print("The Brand stored is as",lst[2])
    choose = str(input("Press y for changing the existing Price."))
    if(choose == 'y' or choose == 'Y'):
        price = str(input("Enter new Price:"))
        lst[2] = price
    writeUpdateData(lst)    
def updateBrand(lst):
    print("The Brand stored is as",lst[1])
    choose = str(input("Press y for changing the existing brand."))
    if(choose == 'y' or choose == 'Y'):
        newbrand = str(input("Enter new brand:"))
        lst[1] = newbrand
    writeUpdateData(lst) 
def updateProduct():
    productid=str(input("Enter Product ID: "))
    lst = searchByProductId(productid)
    print(lst)
    print("press 1 for Brand\npress 2 for Price\npress 3 for  Stock\npress 4 for Modle\nPress 5 for Varient\nPress 6 for   Color")
    choose = int(input("enter your choice:"))
    if(choose == 1):
        updateBrand(lst)
    if(choose == 2):
        updatePrice(lst)
    if(choose == 3):
        updateStock(lst)
    if(choose == 4):
        updateModle(lst)
    if(choose == 5):
        updateVarient(lst)
    if(choose == 6):
        updateColor(lst)
def formatDataByTextFile(data):
    another = []
    templst = []
    for line in data:
        templst.append(' '.join(line.split()))
    for i in templst:
        another.append(i.split(" "))
    return another
def searchByBrand(brand):
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    print(header, end="")
    templst = []
    for i in range(len(data)):
        if brand in data[i]:
            templst.append(data[i])
    for i in range(len(templst)):
        print(templst[i], end="")
def searchByPrice(price):
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    lst = []
    print(header, end="")
    for i in range(len(data)):
        if (price in data[i]):
            lst.append(data[i])
    for i in range(len(lst)):
        print(lst[i], end="")
def formatingData():
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    listFormat = formatDataByTextFile(data)
    return listFormat
def searchByStock(stock):
    listFormat = formatingData()
    record = []
    for i in listFormat:
        for j in i:
            if i.index(j) == 3:
                if j == stock:
                    record.append(i)
  
    temp =""
    if(record != []):
        for i in range(len(record)):
            for j in range(len(record[i])):
                temp = temp + "{:15s}".format(str(record[i][j]))
        temp = temp+"\n"
        print(temp)
    else:
        print("no item")
def searchByModle(modle):
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    print(header, end="")
    templst = []
    for i in range(len(data)):
        if modle in data[i]:
            templst.append(data[i])
    for i in range(len(templst)):
        print(templst[i], end="")
def searchByVarient(varient):
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    print(header, end="")
    templst = []
    for i in range(len(data)):
        if varient in data[i]:
            templst.append(data[i])
    for i in range(len(templst)):
        print(templst[i], end="")
def searchByColor(color):
    f = open("product.txt", "r")
    data = f.readlines()
    header = data.pop(0)
    print(header, end="")
    templst = []
    for i in range(len(data)):
        if color in data[i]:
            templst.append(data[i])
    for i in range(len(templst)):
        print(templst[i], end="")
def searchProduct():
    print("press 1 for Brand\npress 2 for Price\npress 3 for Stock\npress 4 for Modle\nPress 5 for Varient\nPress 6 for Color \nPress 7 for view all \nPress 8 for Search Range ")
    choose = int(input("enter your choice:"))
    if(choose == 1):
        brand = str(input("Enter Brand Name:"))
        searchByBrand(brand)
    if(choose == 2):
        price = str(input("Enter Price:"))
        searchByPrice(price)
    if(choose == 3):
        stock = str(input("Enter Brand Stock:"))
        searchByStock(stock)
    if(choose == 4):
        modle = str(input("Enter Modle:"))
        searchByModle(modle)
    if(choose == 5):
        varient = str(input("Enter Storage:"))
        searchByVarient(varient)
    if(choose == 6):
        color = str(input("Enter Color:"))
        searchByColor(color)
    if(choose == 7):
        f = open("product.txt", "r")
        data = f.read()
        print(data)
    if(choose==8):
        first_range=str(input("Enter First Price:"))
        last_range=str(input("Enter last Price:"))
        searchRange(first_range,last_range)

def dashboard(username):
    print()
    print()
    current_time = datetime.now().strftime("%D %H:%M:%S")
    print(current_time, 20*" ", "Dashboard", 20*" ", username)
    choice = str(input(
        "Type 'search' for product data by their characterstics or 'add' for new product Type 'update' for Upadte Product Type 'delete' for Delete Product>>"))
    if(choice == "search"):
        searchProduct()
    elif(choice == "add"):
        addNewProduct()
    elif(choice=="update"):
        updateProduct()
    elif(choice=="delete"):
        deleteProduct()
def addNewProduct():
    productid = str(input("Enter Product ID:"))
    brand = str(input("Enter Brand Name:"))
    price = int(input("Enter Price:"))
    stock = str(input("Enter Brand Stock:"))
    modle = str(input("Enter Modle:"))
    varient = str(input("Enter Varient:"))
    color = str(input("Enter Color:"))
    temp = ""
    product = [productid, brand, price, stock, modle, varient, color]
    head = "{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}{:15s}\n".format(
        "ProductID", "Brand", "Price", "Stock", "Modle", "Varient", "Color")
    for i in product:
        temp = temp + "{:15s}".format(str(i))
    temp = temp+"\n"
    print(head+temp)
    print("Your Product Add Successfully!!")
    f = open("product.txt", "a")
    f.write(temp)
    f.close() 
def ForgotPassword():
    newname=str(input("Enter New Username:"))
    newpassword=str(input("Enter New Password:"))
    temp=[newname,newpassword]
    f=open("login.txt","w")
    for i in temp:
        f.write(i+'\n')
    f.close()
def login(tryattempt):
    print("Welcome to Mobile App")
    username = str(input("enter your username:"))
    password = str(input("enter your password:"))
    file = open("login.txt", "r")
    temp = file.read().split()
    if((username == temp[0]) and (password == temp[1])):
        dashboard(username)
       
    else:
        print("Your username or password is incorrect please try again!")
        if(tryattempt < 2):
            login (tryattempt=tryattempt+1)
            print("Forggoton Password??")
            s=str(input("press 'f' for Forget Password:"))
            if(s=='f'):
                ForgotPassword()
            else:
                login(tryattempt)

login(1)

