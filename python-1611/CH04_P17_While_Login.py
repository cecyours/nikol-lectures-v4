password = 'dhruv'
attempt = ""

trial = 0

while attempt != password:
    trial+=1
    if (trial >=4):
        print("Your limit is reached , try again later")
        break
    print("You left only "  ,4-trial, "attempt")
    attempt = input("Enter Password : ")
    


print("Access Granted")