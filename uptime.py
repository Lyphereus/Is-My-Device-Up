import subprocess
import platform

def connection_test(host, count):
    try:
        current_os = platform.system()

        output_file = open("report.txt", "w")

        if current_os.lower() == "windows":
            param = "-n"
            cmd = ["ping", param, count, host]
        else:
            param = "-c"
            cmd = ["ping", param, count, host]

        print(f"Checking connectivity to {host} ...")

        response = subprocess.call(cmd, stdout=output_file)

        if response == 0:
            print(f"Status: ACTIVE")
        elif response == 1:
            print("Status: DEAD")
        else:
            print("An error has occured. Please try again later!")
    except KeyboardInterrupt:
        exit()

target = input("Enter IP: ")
counts = input("Number of Packets: ")

connection_test(target, counts)

