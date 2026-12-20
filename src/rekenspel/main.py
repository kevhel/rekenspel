from colorama import Back, Fore, init, Style
import numpy as np
from art import text2art
import time
from blessed import Terminal
import inquirer
import time

init(autoreset=True)

def user_input():
    questions = [
    inquirer.Text(name="max_val",
                  message="Hoogste getal voor oefeningen:",
                  validate=lambda _,c: 1 <= int(c) < 100,
                  default="10"),
    inquirer.Text(name="aantal_oef",
                      message="Aantal oefeningen:",
                      validate=lambda _,c: 1 <= int(c) < 100,
                      default="10"),
    inquirer.List("oef_mode",
                  message="Kies een speltype:",
                  choices=['splitsoefeningen','Plus/min-sommen','gemengd'])
    ]
    answers = inquirer.prompt(questions)
    return answers

def willekeurig_getal(max_val: int, min_val: int = 1) -> int:
    if max_val <= min_val:
        return min_val
    return int(np.random.randint(min_val, max_val + 1))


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


def toon_header_en_instructies() -> None:
    print(Fore.WHITE + Back.BLUE + text2art("Rekenspel!"))
    print(Fore.CYAN + "Instructies:")
    print("  • Vul bij een splitsschema het ontbrekende getal in (op de plek van '.').")
    print("  • Reken bij plus- en minsommen het antwoord uit.")
    print("  • Typ op elk moment 'stop' als je eerder wilt afsluiten.\n")


def toon_feedback(juist: bool, juist_antwoord: int | None = None) -> None:
    print()
    if juist:
        print(Fore.GREEN + Style.BRIGHT + text2art("JUIST!", font="small").rstrip())
    else:
        print(Fore.RED + Style.BRIGHT + text2art("FOUT!", font="small").rstrip())
        if juist_antwoord is not None:
            print(Fore.RED + f"Het juiste antwoord was: {juist_antwoord}")
    print()
    time.sleep(1.2)


def vraag_getal(prompt: str, sta_stop_toe: bool = False) -> int | None:
    while True:
        raw = input(prompt).strip().lower()
        if sta_stop_toe and raw == "stop":
            return None
        try:
            return int(raw)
        except ValueError:
            print(Fore.YELLOW + "Typ een geldig getal" + (" (of 'stop')." if sta_stop_toe else "."))



def oefening(max_val: int, splits: bool = False) -> tuple[bool, bool]:
    """Retourneert (ga_verder, was_juist)."""
    totaal = willekeurig_getal(max_val, min_val=1)
    links = willekeurig_getal(totaal, min_val=0)
    rechts = totaal - links

    if splits:
        keuze = willekeurig_getal(3, min_val=1)
        if keuze == 1:
            print(render_splitsschema(str(totaal), str(links), "."))
            juist = rechts
        elif keuze == 2:
            print(render_splitsschema(str(totaal), ".", str(rechts)))
            juist = links
        else:
            print(render_splitsschema(".", str(links), str(rechts)))
            juist = totaal
    else:
        if willekeurig_getal(2, min_val=1) == 1:
            print(text2art(f"{totaal} - {links} = "))
            juist = rechts
        else:
            print(text2art(f"{links} + {rechts} = "))
            juist = totaal

    antwoord = vraag_getal("Antwoord (of 'stop'): ", sta_stop_toe=True)
    if antwoord is None:
        return False, False

    if antwoord == juist:
        toon_feedback(True)
        return True, True

    toon_feedback(False, juist)
    return True, False

def main():
    term = Terminal()
    with term.fullscreen():
        toon_header_en_instructies()
        antwoord = user_input()
        max_val = int(str(antwoord["max_val"]))
        n_oef = int(str(antwoord["aantal_oef"]))
        dict_keuzes = {
            'splitsoefeningen': 1,
            'Plus/min-sommen': 2,
            'gemengd': 3
        }
        keuze = str(antwoord["oef_mode"])
        keuze = dict_keuzes[keuze]

        score = 0
        gedaan = 0

        while n_oef is None or gedaan < n_oef:
            if keuze == 1:
                is_splits = True
            elif keuze == 2:
                is_splits = False
            else:
                is_splits = willekeurig_getal(2, min_val=1) == 1

            ga_verder, was_juist = oefening(max_val, splits=is_splits)
            if not ga_verder:
                break
            gedaan += 1
            if was_juist:
                score += 1

        print(f"\nKlaar! Je had {score} van de {gedaan} oefeningen juist.")

        time.sleep(2)

if __name__ == "__main__":
    main()