import os

money = 50
rep = 10

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("(Press Enter to continue...)")
    clear()

name = input("What is your name? ")
gender = input("Choose (1=female, 2=male): ")

while gender != "1" and gender != "2":
    print("Invalid choice. Please try again.")
    gender = input("Choose (1=female, 2=male): ")

if gender == "1":
    player_gender = "female"
else:
    player_gender = "male"

clear()
print(f"You are a detective, Nait {name} — {player_gender}.")
print(f"You have £{money}, and your reputation is {rep}*.")
pause()

def show_player_profile(name):
    print("╔══════════════════════════════════════╗")
    print(f"║  NAIT {name}")
    print("║  23 — Algeria — ENTP")
    print("║  Computer Science")
    print("║  Private Investigator, Greyholm")
    print('║  "A charming mind, a stubborn heart."')
    print("╚══════════════════════════════════════╝")

def show_lukas_profile():
    print("╔══════════════════════════════════════╗")
    print("║  LUKAS VALÍN")
    print("║  23 — Spain — ISTP")
    print("║  Computer Science")
    print("║  Programmer — Unemployed (practically)")
    print("╚══════════════════════════════════════╝")

def show_nora_profile():
    print("╔══════════════════════════════════════╗")
    print("║  NORA KALIS")
    print("║  21 — Greece — INFJ")
    print("║  Behavioral Psychology")
    print("║  Student — Greyholm Academy")
    print("╚══════════════════════════════════════╝")

def scene_office(name):
    print("[Office. Rain taps on the window. Nait arranges the furniture.]")
    print('You: "There. A real office. A real title. Now I just need clients."')
    pause()
    show_player_profile(name)
    pause()
    print("[Knock — LUKAS enters, laptop under arm, coffee in hand.]")
    print('Lukas: "Look at the great dreamer. A famous private detective —')
    print('in a tiny office above a laundry. So... you are really doing this?"')
    pause()
    show_lukas_profile()
    pause()
    print("[NORA enters behind him, calm.]")
    print(f'Nora: "Do not tease {name}. He is just starting. And look at you —')
    print('practically unemployed."')
    pause()
    show_nora_profile()
    pause()
    print('Lukas: (mock gasp) "Your Majesty! The queen has arrived.')
    print('Are you his judge today, or his lawyer?"')
    pause()
    print('You: "Look at me, you children. I will be a known detective —')
    print('and I will fund you both. So sit down and be quiet."')
    pause()
    print('Nora: (sitting, pouring tea) "Ignore him. He is always like this."')
    print("[Lukas collapses onto the couch. Nora places a folder on the desk.]")
    print('Nora: "Look at this research proposal. It is shared between our class')
    print('and the investigators\' class. I think it will help you."')
    pause()
    print('You: (reading the title) "Still persistent, as always. Thank you. Really."')
    pause()

def scene_academy(name):
    print(f"[Greyholm Academy, library. NAIT {name} walks past tables, spots LUKAS typing.]")
    print('You: (sitting nearby) "You are in my class, are not you? What is your name?"')
    pause()
    print('Lukas: (without looking up) "Lukas Valín. And I do not think we will get along."')
    pause()
    print('You: "Fair. You seem hard to get along with. But I am a charming person —')
    print('you will wish you knew more about me. Your name sounds familiar.')
    print('Room 061, by any chance?"')
    print('[Lukas looks up.]')
    pause()
    print('Lukas: "…Yes. And I do not want a smug roommate."')
    pause()
    print(f'You: (grinning, hand out) "Nice to meet you, roommate. I am Nait {name}.')
    print('By the way — those new commands you are using. Teach me."')
    print('[Lukas sighs, but a small smile escapes. They work together.]')
    pause()
def scene_cafe(name):
    print("[A small café in Greyholm. Rain on the windows. NAIT and LUKAS sit with coffee.]")
    print("[Behind them, NORA sits alone, reading.]")
    pause()
    print("[A homeless man enters, soaked, holding a few coins.]")
    print('Homeless man: "One biscuit, please... the cheapest."')
    pause()
    print('Waiter: "Out. You are scaring customers."')
    pause()
    print("[Nait stands up immediately. Lukas stays seated, but raises his voice.]")
    print('Lukas: "Sir, I am sure the health inspector would love to hear how you treat')
    print('people in the rain. I have his number. Should I call?"')
    pause()
    print('Waiter: (flustered) "I— I will call the manager!"')
    pause()
    print("[The MANAGER appears. Before he speaks, NORA stands up, phone in hand.]")
    print('Nora: (calm, firm) "Before you say anything — I have the waiter\'s words')
    print('recorded. This is a public café. One post online, and people will know')
    print('what kind of place this is."')
    pause()
    print("[The manager stares. Then turns to the waiter.]")
    print('Manager: "Apologize. And give the man a job expressing my regret — the kitchen needs hands."')
    pause()
    print("[The waiter mumbles an apology. The homeless man smiles. The café settles.]")
    pause()
    print("[Nora turns to Nait and Lukas, noticing their Academy badges.]")
    print('Nora: "You are from the Academy. Both of you?"')
    pause()
    print('You: "Yes. Computer Science."')
    pause()
    print('Nora: (smiling) "Psychology. Let us exchange numbers.')
    print('I have a feeling we will need each other."')
    pause()
    print("[They exchange numbers. The rain keeps falling.]")
    print("[Three people who defended a stranger — not knowing they were already friends.]")
    pause()
scene_office(name)
scene_academy(name)
scene_cafe(name)
