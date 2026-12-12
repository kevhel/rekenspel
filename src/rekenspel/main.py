import numpy as np
from colorama import Fore, Back, init
import subprocess as cli
from art import *

init(autoreset=True)

def willekeurig_getal(max):
    if max == 1:
        waarde = 1
    else:
        waarde = np.random.randint(1,max +1)
    return waarde

def render_splitsschema(totaal: str, links: str, rechts: str) -> str:
    return (
        f"    +---+\n"
        f"    | {totaal:^1} |\n"
        f"    +---+\n"
        f"   /     \\\n"
        f"  /       \\\n"
        f"+---+   +---+\n"
        f"| {links:^1} |   | {rechts:^1} |\n"
        f"+---+   +---+"
    )

# Voorbeeld zoals in de afbeelding: 3 gesplitst in 2 en een leeg vakje
print(render_splitsschema("3", "2", " "))

def oefening(max_val, splits=False):

    v1 = willekeurig_getal(max_val)
    v2 = willekeurig_getal(v1) 
    v3 = v1 - v2   

    bool_plus = willekeurig_getal(2)
    

    if splits:
        if bool_plus == 1:
            print(render_splitsschema(str(v1),str(v2), "."))
            juist = v3
        else:
            print(render_splitsschema(".",str(v2), str(v3)))
            juist = v1
        antwoord = input("Antwoord: ")
    else:
        if bool_plus == 1:
            oef = text2art(f"{v1} - {v2} = ")
            juist = v3
        else:
            oef = text2art(f"{v3} + {v2} = ")
            juist = v1
    
        antwoord = input(oef)


    if antwoord == "stop":
        return False
    else:
        if int(antwoord) == juist:
            print(Fore.WHITE + Back.GREEN + "juist!")
        else:
            print(Fore.WHITE + Back.RED + "fout!")
        return True

if __name__ == "__main__":
    cli.run("clear")
    header = "Welkom bij het rekenspel!"
    header_art = text2art(header)
    print(Fore.WHITE + Back.BLUE + header_art)
    n_oef = int(input ("Hoeveel oefeningen wil je doen?  "))
    max_val = 9
    verder_doen = True
    oef_nr = 0
    while verder_doen:
        verder_doen = oefening(max_val, True)
        oef_nr = oef_nr + 1
        if oef_nr == n_oef:
            verder_doen = False



