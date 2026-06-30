import sys
input = sys.stdin.readline

string=[0]*3
for i in range(3):
    string[i]=input().rstrip()

for i in range(3):
    if string[i].isdigit():
        string[i]=int(string[i])+3-i
        if string[i]%3==0 and string[i]%5==0:
            print('FizzBuzz')
        elif string[i]%3==0:
            print('Fizz')
        elif string[i]%5==0:
            print('Buzz')
        else:
            print(string[i])
        break

        