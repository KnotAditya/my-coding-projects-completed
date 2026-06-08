#1st option - Wheel of Fortune
#2nd option - Fight
#3rd option - steal the emerald
#4th option - Running away
#5th option - you walk into the room and fall into spikes
#6th option - wheel of Unfortune
#7th option - no clip back
import random as rand
from time import perf_counter

#script:
doors = "Which way do you go? \n [1] Door One \n [2] Door  Two \n [3] Door Three \n [4] Door Four \n [5] Door Five \n [6] Door six \n [7] Door seven \n User:"

choice = 0
door3_survived = False
while(True):
    win = False
    if door3_survived == True:
        doors = "Which way do you go? \n [1] Door One \n [2] Door  Two \n [4] Door Four \n [5] Door Five \n [6] Door six \n [7] Door seven \n User:"
    if choice == 0:
        print("you walk into a temple.")
        print("the doors close behind you")
        print("the torchs light the hallway into a big ballroom")
        print("there is 5 doors which lead somewhere")
        choice = int(input(doors))

    #door 1
    if choice == 1:
        print("You entered the room called THE WHEEL OF FORTUNE")
        print('WHEEL OF FORTUNE \n Millon Dollars - 20% \n Escape Freely - 5% \n Fall through the trapdoor which leads to spikes - 55% \n The trapdoor takes you to another room (room 3) - 20% \n')
        choiceSpin = int(input('Spin the Wheel? \n [1] Yes \n [2] No \n User:'))
        if choiceSpin == 1:
            probability = rand.randint(1,100)
            if probability >= 1 and probability <= 20:
                print("A massive wall opens up, and Million Dollars fall onto you")
                print("you suffocate to death due to drowning in money")
                break
            elif probability >= 21 and probability <= 26:
                print("A massive wall opens up, with a sign that says ESCAPE FREELY")
                win = True
                break
            elif probability >= 27 and probability <= 47:
                print("you walk onto a trapdoor which takes you to another room")
                choice = 3
            else: 
                print("you walk onto a trapdoor and Fall into spikes")
                break
        elif choiceSpin == 2:
            choice = 0
            continue

    #door 2    
    if choice == 2:
        print("You entered a massive room, there is a creature, half man and half horse wielding a sword")
        print("you see beneath your feet, a sword, a shield, a spear, a net and a trident") 
        #probality of horse man hitting you 10%, every time he misses you to choose a weapon, you only shield twice
        #you can only use attacking item once, horseman has 3 hearts, attacking item takes 1
        #if you win you leave the temple free, if you get hit once you die
        Mlife = 3
        Ylife = 1
        Inventory = 0
        IllegalMove = False
        handWeapon = 0
        stun = False
        block = False
        currentWeapons = ['sword', 'shield', 'spear', 'net', 'trident']
        while Mlife != 0 and Ylife != 0:
            print("[1] Pick up a weapon \n [2] Attack the horseman")
            choiceFight = int(input('[1] or [2] \n User:'))
            if choiceFight == 2:
                if handWeapon > 0:
                    Mlife -= 1
                    handWeapon -= 1
                    print('The horseman only has ' + str(Mlife) + ' lives left!')
                else:
                    print('No Weapon in your hand!')
                if stun:
                    print('You threw the net on the horseman')
                    print('He\'s been stunned!')
            elif choiceFight == 1:
                choose = input('Which weapon? User:')
                if not choose in currentWeapons:
                    print('You chose wrong')
                    IllegalMove = True
                    break
                else:
                    index = currentWeapons.index(choose)
                    print('You took the ' + currentWeapons[index])
                    currentWeapons.remove(choose)
                    print('Weapons Left ')
                    for weapon in currentWeapons:
                        print(weapon)
                    if choose == 'net':
                        stun = True
                        pickupcounter = 1
                        continue
                    elif choose == 'shield':
                        block = True
                    else:
                        handWeapon += 1
            if not stun:
                print('The horseman attacks')
                probability = rand.randint(1,100)
                if(probability >= 1 and probability <= 31):
                    if block:
                        print('You blocked the horseman\'s attack!')
                        print('Your shield broke!')
                        block = False
                        continue
                    print('The horseman\'s attack hit you!')
                    Ylife = 0
                    break
                else:
                    print('The horseman missed!')
            elif stun:
                print('The horseman is stunned!')
                stun = False
        if Mlife == 0:
            print('You killed the Monster!')
            win = True
            break
        elif Ylife == 0 or IllegalMove:
            break   

    #door 3
    if choice == 3:
        print("You entered a room with an bright, green emerald in the middle ")
        print("[1] You walk up to the emerald")
        print("[2] You turn around an exit the room")
        choice1 = int(input("[1] or [2] \n User:"))
        
        if choice1 == 1: 
            print("you pick up the huge emerald")
            print("you hear a grinding noise")
            print("the wall in front of you goes up and you hear loud rumbling")
            print("you look closely and see a boulder")
            print("[1] drop the emerald and run")
            print("[2] carry the emerald and run")
            t1_start = perf_counter()
            choiceEmerald = int(input("[1] or [2] \n User:"))
            
            if choiceEmerald == 1:
                print("you drop the emerald in a haste and make a dash towards the exit")
                print("you barely stumble out the door, you look back and see the emerald, crushed")
                print("the doors close infront of you")
                door3_survived = True
                choice = 0
                continue
            
            if choiceEmerald == 2:
                print("you carry the emerald and dash towards the exit")
                print("you look at the door, it is a few meters away")
                print("suddenly, you trip and fall, shattering the emerald")
                print("you look back and see the giant boulder coming fast")
                print("you get crushed to death")
            break

            t1_stop = perf_counter()
            if t1_stop-t1_start < 15:
                break

        if choice1 == 2:
            print("you turn back and exit the room") 
            choice = 0
            continue

    #door 4    
    if choice == 4:
        print("You turn around and see the door has disappeared and turned into a long corridor, your standing ontop of a trapdoor, it looks stuck and rusty")
        print("[1] walk along with the corridor \n [2]stay where you are")
        choiceWalk = int(input("[1] or [2] \n User:"))

        if choiceWalk == 1:
            print("you start to walk and pick up the pace, due to not wanting to stay in this temple any longer than needed")
            print("you continue walking for some time, suddenly, you see glowing bright yellow eyes in the darkness")
            print("[1] walk around the creature \n [2] stay where you are")

            choiceWalk2 = int(input("[1] or [2] \n User:")) 
            
            if choiceWalk2 == 1:
                print("you slowly move around the creature, staring deep into its bright yellow eyes")
                print("the black body is camouflaged by the darkness of the corridors")
                print("the creature roars")
                print("[1] continue moving \n [2] stay where you are")

                choiceWalk3 = int(input("[1] or [2] \n User:"))

                if choiceWalk3 == 1:
                    print("you start to see the body of the creature, it looks like a panther, with sharp claws and massive teeth")
                    print("you continue to walk around the creature slowly, cautiously.")
                    print("you try to not make sudden movements.")
                    print("you freeze")
                    print("the creature walks up to you, slowly")
                    print("stares deep within your soul")
                    print("the creature sniffs you, he suddenly bites your hand")
                    print("you scream, the creature, frightned, runs away")
                    print("you continue walking and reach the end of the corridor \n you see 2 doors")
                    print("[1] is the door on the left \n [2] is the door on the right")

                    choiceWalk4 = int(input("[1] or [2] \n User:"))

                    if choiceWalk4 == 1:
                        print("there is a trapdoor")
                        print("[1] stand on the trapdoor or [2] go back and go through the door on the right")

                        choiceWalkdoor1 = int(input("[1] or [2] \n User:"))

                        if choiceWalkdoor1 == 1:
                            print("you stand ontop of the trapdoor, you fall through")
                            choice = 2
                            continue #NOT FINISHED ############################################################################

                        if choiceWalkdoor1 == 2:
                            choiceWalk4 = 2
                    
                    if choiceWalk4 == 2:
                        print("there is a trapdoor")
                        print("[1] stand on the trapdoor or [2] go back and go through door 2")

                        choiceWalkdoor2 = int(input("[1] or [2] \n User:"))

                        if choiceWalkdoor2 == 1:
                            print("you stand ontop of the trapdoor, you fall through")
                            print("you feel the air blowing on your skin")
                            print("you feel a sharp piercing pain on your chest")
                            print("you died by falling ontop of spikes")
                        break

                        if choiceWalkdoor2 == 2:
                            choiceWalk4 = 1             
                    
            if choiceWalk2 == 2:
                print("you freeze, the creature walks closer")
                print("the creature look like a panther, sharp claws and massive teeth")
                print("the creature walks up to you cautiously, staring deep into your soul")
                print("he pounces on you, gripping your neck tight, until you die from blood loss")
            break
            
        if choiceWalk == 2:
            print("you stay where you are")
            probability_choiceWalk = rand.randint(1,100)
            if(probability_choiceWalk == 1 ):
                print("the trapdoor opens and you fall into it")
                print("the chasm is pitch black and you feel a instant piercing pain through your chest")
                break
            else:
                continue 
            
        
    #door 5    
    if choice == 5:
        print("You entered a room, there is only a trapdoor")
        print("you stand ontop of the trapdoor, it opens and you fall into it")
        print("the chasm is pitch black and you feel a instant piercing pain through your chest")
        break

    #door 6
    if choice == 6:
        print("you enter a room that is labeled THE WHEEL OF UNFOURTUNE")
        print("[1] spin the wheel \n [2] go back")

        choiceSpinun = int(input("[1] or [2] \n User:"))

        if choiceSpinun == 1:
            choiceSpin = 1
            #############################NOT FINISHED ############################################################################################
        if choiceSpinun == 2:
            choice = 0
            continue

    #door 7
    if choice == 7:
        print("you open the door, you see the bright, yellow sun, The blue sky and the white clouds")
        print("you see flowers blooming in the distance")
        print("[1] exit \n[2] go back")

        choicenoclip = int(input("[1] or [2] \n User:"))

        if choicenoclip == 1:
            print("you walk forward, feeling the cool air on your skin")
            print("you take a deep breath in, suddenly, you trip")
            print("you fall flat on your face")
            probability_choice = rand.randint(1,100)
            if(probability_choice == 1 ):
                print("you look up, to find yourself ontop of the mountain, the breeze hitting your face while looking at the sunset")
                win = True
                break
            else:
                print("you look up, to find yourself back at the temple")
            

        if choicenoclip == 2:
            choice = 0 
            continue

if win:
    print('You Win!')
    print("?")
else:
    print("YOU DIED \n GAME OVER")
