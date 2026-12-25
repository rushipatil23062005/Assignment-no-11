def reverse_A(n):
    if n == n[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")

def main():
    n = input("Enter number: ")
    reverse_A(n)

main()