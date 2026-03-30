#TODO:
# ЗРОБЛЕНО *Додати так, аби на натуральні 8 чи 9 ніхто не брав третю карту
# *Додати ставки


import random 

deck = {
    "♠A": 1,
    "♠K": 0,
    "♠Q": 0,
    "♠J": 0,
    "♠10": 0,
    "♠9": 9,
    "♠8": 8,
    "♠7": 7,
    "♠6": 6,
    "♠5": 5,
    "♠4": 4,
    "♠3": 3,
    "♠2": 2,
    "♡A": 1,
    "♡K": 0,
    "♡Q": 0,
    "♡J": 0,
    "♡10": 0,
    "♡9": 9,
    "♡8": 8,
    "♡7": 7,
    "♡6": 6,
    "♡5": 5,
    "♡4": 4,
    "♡3": 3,
    "♡2": 2,
    "♣A": 1,
    "♣K": 0,
    "♣Q": 0,
    "♣J": 0,
    "♣10": 0,
    "♣9": 9,
    "♣8": 8,
    "♣7": 7,
    "♣6": 6,
    "♣5": 5,
    "♣4": 4,
    "♣3": 3,
    "♣2": 2,
    "♢A": 1,
    "♢K": 0,
    "♢Q": 0,
    "♢J": 0,
    "♢10": 0,
    "♢9": 9,
    "♢8": 8,
    "♢7": 7,
    "♢6": 6,
    "♢5": 5,
    "♢4": 4,
    "♢3": 3,
    "♢2": 2
}

def get_player_hand():
    card1 = random.choice(list(deck))
    card1_value = deck.get(card1)
    card2 = random.choice(list(deck))
    card2_value = deck.get(card2)
    p_result = card1_value + card2_value
    if p_result >= 10:
        p_result -= 10
    print (f"Player's cards are {card1} and {card2}.")
    print (f"Player's total is {p_result}.")
    return p_result   

def get_banker_hand():
    card1 = random.choice(list(deck))
    card1_value = deck.get(card1)
    card2 = random.choice(list(deck))
    card2_value = deck.get(card2)
    b_result = card1_value + card2_value
    if b_result >= 10:
        b_result -= 10
    print (f"Banker's cards are {card1} and {card2}.")
    print (f"Banker's total is {b_result}.")
    return b_result   

def drawing_third_card():
    #Rules when to draw 3r card for the banker
    rule1_bankercard = [0, 1, 2]

    rule2_playercard = [0, 1, 2, 3, 4, 5, 6, 7, 9]

    rule3_playercard = [2, 3, 4, 5, 6, 7]

    rule4_playercard = [4, 5, 6, 7]

    rule5_playercard = [6, 7]
    #Hands
    player = get_player_hand()

    banker = get_banker_hand()
    #Player's 3rd card
    if player == 8 or player == 9 or banker == 8 or banker == 9:
        pass
    else:
        if player <= 5:
            p_card3 = random.choice(list(deck)) 
            p_card3_value = deck.get(p_card3)
            player += p_card3_value
            while player >= 10:
                player -= 10
            print (f"Player draws the 3rd card. The 3rd card is {p_card3}.")
            print (f"Player's total amount is now {player}.")
        else:
            #Players doesn't have 3rd card
            p_card3 = "None"
        
        #Banker's 3rd card
        if banker <= 5 and p_card3 == "None":
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")
        elif banker in rule1_bankercard:
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")
        elif banker == 3 and p_card3_value in rule2_playercard:
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")
        elif banker == 4 and p_card3_value in rule3_playercard:
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")
        elif banker == 5 and p_card3_value in rule4_playercard: 
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")
        elif banker == 6 and p_card3_value in rule5_playercard:                   
            b_card3 = random.choice(list(deck)) 
            b_card3_value = deck.get(b_card3)
            banker += b_card3_value
            while banker >= 10:
                banker -= 10
            print (f"Banker draws the 3rd card. The 3rd card is {b_card3}.")
            print (f"Banker's total amount is now {banker}.")

    #Check winnings
    if player > banker:
        print (f"{player} beats {banker}. Player wins!")
    elif banker > player:
        print (f"{banker} beats {player}. Banker wins!")
    elif player == banker:
        print (f"Player has {player}, banker has {banker}. That's a tie!")
    else:
        print ("ERROR")


while True:
    drawing_third_card()
    print ("   ")
    answer = input("Press enter to play, press q to quit).")
    print ("   ")
    print ("   ")
    print ("   ")
    if answer == "q":
        break







