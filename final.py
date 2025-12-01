def game():
 guess_name="giraffe"
 guess=""
 max_limit=0
 while guess!=guess_name and max_limit<4:
     guess=input("enter your guess: ").strip().lower()
     max_limit+=1
     if guess !=guess_name and max_limit==1:
        print("try again")
        print("hint1:it is a animal")
     elif guess !=guess_name and max_limit==2:
        print("try again")
        print("hint2:it has long neck")
     elif guess !=guess_name and max_limit==3:
        print("try again")
        print("hint3:it eats green leaves and its name starts with g and ends with e")
 if guess!=guess_name and max_limit>3:
    print("limit over better luck next time")
    restart=input("if you want to restart say restart : ")
    if restart=="restart":
     game()
 else:
  print("you won!")
 print("game over")
game()