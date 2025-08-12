import subprocess
import socket

def open_port():
    try:
        flag = 0
        ip = input("enter IP address to find open ports : ")
        start_port = int(input("enter starting port number : "))
        end_port = int(input("enter ending Port number : "))
        if start_port == " ":
            start_port = 1

        if start_port > end_port:
            print("starting port is larger than ending port so starting be 1")
            start_port = 1

        print("open ports are : ")
        try:
            for port in range(start_port, end_port + 1):
                s = socket.socket()
                s.settimeout(0.0001)
                response = s.connect_ex((ip, port))

                if response == 0:
                    print(f"port :{port} is open")
                    flag = 1
        except:
            print("Invalid IP address")

        if flag == 0:
            print("all ports are closed..")
    except:
        print("\nyou are exit the programme")

try:
    choice = input("1.Active ports IP \n2.IP open ports \nenter the number : ")
    if choice == "1":
        subprocess.run("netstat -an", )
        result = input("if you want to scan open ports of IP enter yes or no : ")
        if result.lower() == "yes":
            open_port()
        elif result.lower() == "no":
            print("Thank you..")
        else:
            print("Invalid input..!")
    elif choice == "2":
        open_port()
    else:
        print("Invalid input")
except:
    print("\nyou are exit the programme")



