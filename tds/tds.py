while True:
    end1 = input("Would you like to exit: ").strip()
    if end1.lower() == "yes":
          break
    task = input("What would you like to do: ").strip()
    if task == "add":
        ta = input("What would you like to add: ").strip()
        with open("tds.txt", "a") as f:
            f.write(ta + "\n")
    elif task == "remove":
        ta2 = input("What would you like to remove: ").strip()
        kept = []
        found = bool(False)
        with open ("tds.txt", "r") as f:
            for line in f:
                if line.strip() != ta2:
                    kept.append(line)
                elif line.strip() == ta2:
                    found = bool(True)
        with open ("tds.txt", "w") as f:
            f.writelines(kept)
            if found == False:
                print ("Not Found")             
    elif task == "view":
        with open("tds.txt", "r") as f:
            for line in f:
                print(line.strip())
    elif task == "clear":
        with open("tds.txt", "w") as f:
            print ("List Cleared")