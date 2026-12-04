cpu = input("Enter the CPU usage percentage: ")
print(f"CPU usage is at {cpu}%")

if int(cpu) > 50:
    print("CPU usage is high. Consider checking running processes.")