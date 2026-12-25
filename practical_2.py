#user input not int use
def Count(no):
    lenght=len(no)
    return lenght

def main():
    no=(input("enter the number:"))

    Ans= Count(no)
    print(Ans)
if __name__ == "__main__":
    main()    