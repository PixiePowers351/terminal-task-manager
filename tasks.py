import os
import time

userInput = ""
main = 'tasks.txt'
tasks = open(main,'r')
tasks = tasks.readlines()
Tasks = []
for x in tasks:
    Tasks.append(x[0:len(x)-1])
tasks = Tasks
newFilter = []
search = False

while True:
    print(f"{main[0:1].upper()}{main[1:len(main)-4]}")
    for x in tasks:
        print(f"- {x}")
    if search == False:
        userInput = input()
    else:
        search = False

    if userInput[0:7] == "done --":
        flag = False
        for x in range(0,len(tasks)):
            if tasks[x] == userInput[7:len(userInput)]:
                if os.path.exists(f"{tasks[x]}.txt"):
                    os.remove(f"{tasks[x]}.txt")
                tasks.pop(x)
                flag = True
                break
        if flag == False:
            print("Error - no such task found.")
            input()
        elif flag == True:
            file = open(main,'w')
            for x in tasks:
                file.writelines(f"{x}\n")
            file.close()

    elif userInput[0:6] == "add --":
        tasks.append(userInput[6:len(userInput)])
        file = open(main,'w')
        for x in tasks:
            file.writelines(f"{x}\n")
        file.close()

    elif userInput == "clear":
        if len(newFilter)!=0:
            toDel = []
            while True:
                flag = False
                for x in newFilter:
                    y = 0
                    while y<len(tasks):
                        if x == tasks[y]:
                            flag == True
                            tasks.pop(y)
                            if os.path.exists(f"{x}.txt"):
                                os.remove(f"{x}.txt")
                        y = y + 1
                if flag == False:
                    break
        else:
            tasks = []
        file = open(main,'w')
        for x in tasks:
            file.writelines(f"{x}\n")
        file.close()       

    elif userInput == "end":
        exit()
    elif userInput == "sort":
        a = "abcdefghijklmnopqrstuvwxyz"
        A = []
        for x in a:
            A.append(x)
        a = A
        while True:
            flag = True
            for x in range(0,len(tasks)-1):
                c = 0
                while tasks[x][c:c+1].lower() == tasks[x+1][c:c+1].lower():
                    c = c + 1
                values = [ord(tasks[x][c:c+1].lower()),ord(tasks[x+1][c:c+1].lower())]
                if values[0] > values[1]:
                    buffer = tasks[x]
                    tasks[x] = tasks[x+1]
                    tasks[x+1] = buffer
                    flag = False
            if flag == True:
                break 
        file = open(main,'w')
        for x in tasks:
            file.writelines(f"{x}\n")
        file.close()

    elif userInput[0:6] == "log --":
        flag = False
        for x in range(0,len(tasks)):
            if tasks[x] == userInput[6:len(userInput)]:
                index = x
                flag = True
                break
        if flag == False:
            print("Error - no such task found.")
            input()
        else:
            flag0 = False
            timer = time.time()
            timeStamps = []
            while True:
                os.system('cls')
                print(f"Currently doing {userInput[6:len(userInput)]}")
                userInput0 = input()
                if userInput0 == "pause":
                    timer = time.time() - timer
                    timeStamps.append(timer)
                    timer = 0
                    os.system('cls')
                    print("Timer paused")
                    input()
                    os.system('cls')
                    print("Timer unpaused")
                    timer = time.time()
                    os.system('cls')
                if userInput0 == "quit":
                    flag0 = True
                    break
                else:
                    break
            if flag0 == False:
                timer = time.time() - timer
                for x in timeStamps:
                    timer = timer + x
                if timer < 60:
                    print(f"You took {int(timer)} seconds to complete the task.")
                elif timer > 60:
                    print(f"You took {int(timer/60)} minutes to complete the task.")
                elif timer > 3600:
                    print(f"You took {int(timer/3600)} hours to complete the task.")
                tasks.pop(index)
                file = open(main,'w')
                for x in tasks:
                    file.writelines(f"{x}\n")
                file.close()
                input()
    elif userInput[0:9] == "switch --":
        if os.path.exists(f"{userInput[9:len(userInput)]}.txt"):
            main = f"{userInput[9:len(userInput)]}.txt"
        else:
            newFile = (f"{userInput[9:len(userInput)]}.txt","w")
            newFile.close()
            main = f"{userInput[9:len(userInput)]}.txt"

        tasks = open(main,"r")
        tasks = tasks.readlines()
        Tasks = []
        for x in tasks:
            Tasks.append(x[0:len(x)-1])
        tasks = Tasks
    elif userInput[0:9] == "search --":
        newFilter = []
        for x in tasks:
            for z in range(0,len(x)):
                if len(x) >= len(userInput)-9:
                    if x[z:len(userInput)-9+z].lower() == userInput[9:len(userInput)].lower():
                        newFilter.append(x)
        if len(newFilter) == 0:
            print("No results found.")
            input()
        else:
            os.system('cls')
            print("Tasks")
            for x in newFilter:
                print(f"- {x}")
            userInput = input()
            search = True

    elif userInput[0:9] == "expand --":
        os.system('cls')
        flag = False
        for x in range(0,len(tasks)):
            if tasks[x] == userInput[9:len(userInput)]:
                index = x
                flag = True
                break
        if flag == False:
            print("Error - no such task found.")
            input()
        else:
            fileName = f"{userInput[9:len(userInput)]}.txt"
            if os.path.exists(fileName) == False:
                subtasks = open(fileName,"w")
                subtasks.close()
            subtasks = open(fileName,"r")
            subtasks = subtasks.readlines()
            Subtasks = []
            for x in subtasks:
                Subtasks.append(x[0:len(x)-1])
            subtasks = Subtasks
            while True:
                print("Tasks")
                for x in subtasks:
                    print(f"- {x}")
                if search == False:
                    userInput = input()
                else:
                    search = False
                if userInput[0:7] == "done --":
                    flag = False
                    for x in range(0,len(subtasks)):
                        if subtasks[x] == userInput[7:len(userInput)]:
                            subtasks.pop(x)
                            flag = True
                            break
                    if flag == False:
                        print("Error - no such task found.")
                        input()
                    elif flag == True:
                        file = open(fileName,'w')
                        for x in subtasks:
                            file.writelines(f"{x}\n")
                        file.close()
                elif userInput[0:6] == "add --":
                    subtasks.append(userInput[6:len(userInput)])
                    file = open(fileName,'w')
                    for x in subtasks:
                        file.writelines(f"{x}\n")
                    file.close()
                elif userInput == "clear":
                    if len(newFilter)!=0:
                        toDel = []
                        while True:
                            flag = False
                            for x in newFilter:
                                y = 0
                                while y<len(subtasks):
                                    if x == subtasks[y]:
                                        flag == True
                                        subtasks.pop(y)
                                    y = y + 1
                            if flag == False:
                                break
                    else:
                        subtasks = []
                    file = open(fileName,'w')
                    for x in subtasks:
                        file.writelines(f"{x}\n")
                    file.close()      
                elif userInput == "sort":
                    a = "abcdefghijklmnopqrstuvwxyz"
                    A = []
                    for x in a:
                        A.append(x)
                    a = A
                    while True:
                        flag = True
                        for x in range(0,len(subtasks)-1):
                            c = 0
                            while subtasks[x][c:c+1].lower() == subtasks[x+1][c:c+1].lower() and (subtasks[x][c:c+1].isalpha() or subtasks[x+1][c:c+1].isalpha()):
                                c = c + 1
                            values = [0,0]
                            for y in range(0,len(a)-1):
                                if subtasks[x][c:c+1].isnumeric():
                                    c1 = c
                                    while subtasks[x][c1:c1].isnumeric():
                                        c1 = c1 + 1
                                    values[0] == int(subtasks[x][c:c1+1])
                                if subtasks[x+1][c:c+1].isnumeric():
                                    c1 = c
                                    while subtasks[x+1][c1:c1+1].isnumeric():
                                        c1 = c1 + 1
                                    values[1] == int(subtasks[x+1][c:c1])
                                if a[y] == subtasks[x][c:c+1].lower():
                                    values[0] = y+10
                                elif a[y] == subtasks[x+1][c:c+1].lower():
                                    values[1] = y+10
                                if values[0] != 0 and values[1]!=0:
                                    break
                            if values[0] > values[1]:
                                buffer = subtasks[x]
                                subtasks[x] = subtasks[x+1]
                                subtasks[x+1] = buffer
                                flag = False
                        if flag == True:
                            break 
                    file = open(fileName,'w')
                    for x in subtasks:
                        file.writelines(f"{x}\n")
                    file.close()
                elif userInput[0:9] == "search --":
                    newFilter = []
                    for x in subtasks:
                        for z in range(0,len(x)):
                            if len(x) >= len(userInput)-9:
                                if x[z:len(userInput)-9+z].lower() == userInput[9:len(userInput)].lower():
                                    newFilter.append(x)
                    if len(newFilter) == 0:
                        print("No results found.")
                        input()
                    else:
                        os.system('cls')
                        print("Tasks")
                        for x in newFilter:
                            print(f"- {x}")
                        userInput = input()
                        search = True
                elif userInput[0:7] == "dump --":
                    tasks.append(userInput[7:len(userInput)])
                    file = open(main,'w')
                    for x in tasks:
                        file.writelines(f"{x}\n")
                    file.close()
                elif userInput == "end":
                    if len(subtasks) == 0:
                        os.remove(fileName)
                    break
                elif userInput[0:6] == "log --":
                    flag = False
                    for x in range(0,len(subtasks)):
                        if subtasks[x] == userInput[6:len(userInput)]:
                            index = x
                            flag = True
                            break
                    if flag == False:
                        print("Error - no such task found.")
                        input()
                    else:
                        timer = time.time()
                        timeStamps = []
                        flag0 = False
                        while True:
                            os.system('cls')
                            print(f"Currently doing {fileName[0:len(fileName)-4]} {userInput[6:len(userInput)]}")
                            userInput0 = input()
                            if userInput0 == "pause":
                                timer = time.time() - timer
                                timeStamps.append(timer)
                                timer = 0
                                os.system('cls')
                                print("Timer paused")
                                input()
                                os.system('cls')
                                print("Timer unpaused")
                                timer = time.time()
                                os.system('cls')
                            elif userInput0[0:7] == "dump --":
                                tasks.append(userInput0[7:len(userInput0)])
                                file = open(main,'w')
                                for x in tasks:
                                    file.writelines(f"{x}\n")
                                file.close()
                            elif userInput0 == "quit":
                                flag0 = True
                            else:
                                break
                        if flag0 == False:
                            timer = time.time() - timer
                            for x in timeStamps:
                                timer = timer + x
                            if timer < 60:
                                print(f"You took {int(timer)} seconds to complete the task.")
                            elif timer > 60:
                                print(f"You took {int(timer/60)} minutes to complete the task.")
                            elif timer > 3600:
                                print(f"You took {int(timer/3600)} hours to complete the task.")
                            subtasks.pop(index)
                            file = open(fileName,'w')
                            for x in subtasks:
                                file.writelines(f"{x}\n")
                            file.close()
                            input()
                else:
                    print("Not a valid command.\nadd --task\ndone --task\nlog --task\nsort\nsearch --field\ndump --task\nend")
                    input()
                os.system('cls')
    else:
        print("\nNot a valid command.\nadd --task\ndone --task\nlog --task\nsort\nsearch --field\nexpand --task\nend")
        input()
    os.system('cls')

    