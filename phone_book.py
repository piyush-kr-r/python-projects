phone_diary={}
while True:

    print("\n1. add item")
    print("2. delete item")
    print("3. show")
    print("4. exit")
    choice = input("choose one: ")
    if choice=="1":
        name=input("enter name: ")
        number=int(input("enter number: "))
        phone_diary[name]=number
        print("added...")
    elif choice=="2":
        choose=input("choose which to delete: ")
        if choose in phone_diary:
            del phone_diary[choose]
            print("item deleted...")
        else:
            print("item dosent exist.")
    elif choice=="3":
        print(phone_diary)
    elif choice =="4":
        break