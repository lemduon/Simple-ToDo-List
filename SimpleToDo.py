to_do = []
count = 1

while True:
    command = input("Input Your Command (Continue/Exit): ").lower()
    if command == "exit":
        if len(to_do) == 0:
            print("Your to-do list is empty!")
            exit()
        print("Here is your to-do list for today: ")
        for i in to_do:
            print(f"{count}. {i}")
            count+=1
        exit()
    if command == "continue":
        task = input("Input task: ")
        to_do.append(task)
        continue
    print("INVALID COMMAND")
