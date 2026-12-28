pwd = input("Enter your master password: ")
mode = input("Would you like to store a new password or retrieve an existing one? (store/retrieve): ").lower()

if(mode == "store"):
    website = input("Enter the website for which you want to store the password: ")
    password = input("Enter the password you want to store: ")
    with open("passwords.txt", "a") as f:
        f.write(f"{website} | {password}\n")
    print(f"Password for {website} stored successfully!")
elif(mode == "retrieve"):
    website = input("Enter the website for which you want to retrieve the password: ")
    with open("passwords.txt", "r") as f:
        passwords = f.readlines()
        for line in passwords:
            stored_website, stored_password = line.strip().split(" | ")
            if stored_website == website:
                print(f"The password for {website} is: {stored_password}")
                break
        else:
            print(f"No password found for {website}.")
else:
    print("Invalid mode selected. Please choose 'store' or 'retrieve'.")    

