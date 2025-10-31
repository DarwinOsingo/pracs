FILENAME = "scouts.txt"
def scout_kill():
    scouts = {}
    try:
        with open(FILENAME,"r") as f:
            for line in f:
                name ,count=line.strip().split(":")
                scouts[name]=int(count)
    except FileNotFoundError:
        print("no previous data found starting afresh")
    return scouts
    
def save_scouts(scouts):
    with open(FILENAME,"w")as f:
        for name,count in scouts.items():
            f.write(f"{name}:{count}")
            print("info saved succesfully")






        
