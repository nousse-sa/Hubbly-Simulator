#hubbly smoking program

import random

while True:

    frame = input("Do you have a frame ?")
    bottle = input("Do you have a bottle ?")
    pipe = input("Do you have a pipe ?")
    head = input("Do you have a head ?")
    flavour = input("Do you have flavour ?")
    foil = input("Do you have a foil ?")
    coal = input("Do you have a coal ?")
    water = input("Can you get water ?")
    lighter = input("Do you have a lighter ?")

    if not (frame == bottle == pipe == head == flavour == foil == coal == water == lighter == "yes"):
        print("Missing Stuff bra,")
    else:
        print("Pipe made.")
        
        break_coal = input("Break the coal ?")

        if break_coal == "yes":
            coal_pieces = random.randint(2,4)
            print("You broke the coal into", coal_pieces, "pieces.")
        else:
            coal_pieces = 1
            
        print("Coal pieces: ", coal_pieces)
            
        light = input("Light the coal ?")

        if light != "yes":
            print("No fire, No smoke.")
        else:
            print("Coal is lit.")
            
            coal_health = coal_pieces * 5
            pulls = 0
            burns = 0
    
        
        print("You can now start smoking, lol.")
        print("Type  'pull'  to smoke.")
        
        while coal_health > 0:
            
            action = input(">> ")
            
            if action == "pull":
                pulls += 1
                coal_health -= 1
                
                burn = random.randint(1, 10)
                
                if pulls == 1:
                    print("No smoke bra....")
                elif pulls < 4:
                    print("Light smoke....")
                elif pulls < coal_pieces * 3:
                    print("Good smoke....")
                else:
                    print("Big smoke....Cough Cough")
                    
                if burn == 1:
                    burns += 1
                    print("Pipe is burning bra...cough cough")
                    print("Open there....")

                    if burns >= 3:
                        print("the pipe is ruined bra")
                        break
            else:
                print("Type  'pull' ")
            
        if burns == 0:
            print("perfect Session bra !!")
        elif burns < 3:
            print("Decent Sesh.")
        else:
            print("Ass session.")
            
    again = input("\nDo you want to smoke another pipe ?")
    if again != "yes":
        print("Byeeee.")
        break
    