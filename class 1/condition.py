player1=input()
player2=input()
if player1==player2:
    print("Draw")
elif (player1 == "rock" and player2 == "scissors")or (player1 == "scissors" and player2 == "paper")or (player1 == "paper" and player2 == "rock"):
    print("Player1 win")
else:
    print("player2 win")



n=int(input())
if n%2==0:
        print("Even")
if n%2!=0:
        print("Odd")
n=int(input())
if n>=18:
        print("Can vote")
else:
        print("Cannot vote")
x=int(input())
y=int(input())
if x>=y:
        print(x)
elif x<=y:
        print(y)
else:
        print(x or y)