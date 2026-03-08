def findPokerHand(hand):
    
    ranks = []
    suits = []
    
    possible_ranks = []
    for card in hand:
        rank = card[:-1]
        suit = card[-1]
    
        #ranks.append(rank)
        suits.append(suit)

        if rank == "A": ranks.append(14)
        elif rank == "K": ranks.append(13)
        elif rank == "Q": ranks.append(12)
        elif rank == "J": ranks.append(11)
        else: ranks.append(int(rank))
    
    # Royal Flush and Straight Flush and Flush
    if len(set(suits)) == 1: # All cards have the same suit
        if 14 in ranks and 13 in ranks and 12 in ranks and 11 in ranks and 10 in ranks:
            possible_ranks.append(10)
        elif max(ranks) - min(ranks) == 4 and len(set(ranks)) == 5:
            possible_ranks.append(9) # Straight Flush
        else:
            possible_ranks.append(6) # Flush
    # Four of a Kind
    if len(set(ranks)) == 2:
        if ranks.count(ranks[0]) == 4 or ranks.count(ranks[1]) == 4:
            possible_ranks.append(8) # Four of a Kind
        else:
            possible_ranks.append(7) # Full House
    # Straight
    if max(ranks) - min(ranks) == 4 and len(set(ranks)) == 5:
        possible_ranks.append(5) # Straight
    # Three of a Kind
    if len(set(ranks)) == 3:
        if ranks.count(ranks[0]) == 3 or ranks.count(ranks[1]) == 3 or ranks.count(ranks[2]) == 3:
            possible_ranks.append(4)
        else:
            possible_ranks.append(3) # Two Pair
    # One Pair
    if len(set(ranks)) == 4:
        possible_ranks.append(2)
    # High Card
    if len(set(ranks)) == 5 and max(ranks) - min(ranks) != 4:
        possible_ranks.append(1)
    
    poker_hands = {10: "Royal Flush", 9: "Straight Flush", 8: "Four of a Kind", 7: "Full House", 6: "Flush", 5: "Straight", 4: "Three of a Kind", 3: "Two Pair", 2: "One Pair", 1: "High Card"}   
    output = poker_hands[max(possible_ranks)]
    print(hand,output)
    return output


if __name__ == "__main__":
    findPokerHand(['AH', 'KH', 'QH', 'JH', '10H']) # Royal Flush
    findPokerHand(['QC','JC','10C','9C','8C']) # Straight Flush
    findPokerHand(['9D', '2D', '9H', '9S', '9C']) # Four of a Kind
    findPokerHand(['5H','5D','5S','2C','2D']) # Full House
    findPokerHand(['2H','5H','7H','9H','KH']) # Flush
    findPokerHand(['9H','8D','7S','6C','5D']) # Straight
    findPokerHand(['4H','4D','4S','9C','2D']) # Three of a Kind
    findPokerHand(['3H','3D','8S','8C','2D']) # Two Pair
    findPokerHand(['6H','6D','3S','9C','2D']) # One Pair
    findPokerHand(['2H','5D','7S','9C','KD']) # High Card
    