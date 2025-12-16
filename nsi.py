votes= { "Alice": ["Bob", "Carole", "Dylan"],"Bob": ["Carole", "Esma"],"Esma": ["Bob", "Alice"],
"Fabien": ["Dylan"],"Carole": [],"Dylan":['Greg'],"Greg" : ["Alice","Dylan","Bob"] }       

anniv= {'Alice': 6, 'Bob': 12, 'Esma': 8, 'Fabien': 6, 'Carole': 12, 'Dylan': 2, 'Greg': 6}



def avotepour(personneA, personneB):
    for personne in votes[personneA]:
        if personne == personneB:
            return True


def compte_voie():
    all_elu = {}

    for votant in votes.values():
        for elu in votant:
            if elu in all_elu:
                all_elu[elu] += 1
            else:
                all_elu[elu] = 1


    return all_elu

def winner(all_elu):
    win_nb = 0
    win_elu = ""
    for elu, elu_nb in all_elu.items():
        if elu_nb > win_nb:
            win_nb = elu_nb
            win_elu = elu
        elif elu_nb == win_nb:
            if win_elu[0].ord() < elu[0].ord():
                win_nb = elu_nb
                win_elu = elu 
    
    return win_elu


print(avotepour("Alice", "Carole"))
print(compte_voie())
print(winner(anniv))