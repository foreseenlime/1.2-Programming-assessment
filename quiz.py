import random
import os
import sys
import time
if sys.platform in ("linux", "darwin"): CLEAR = "clear"
elif sys.platform == "win32": CLEAR = 'cls'
else: exit(1)
def clear_terminal() -> None: os.system(CLEAR)
clear_terminal()
subject_list = ["english", "test"]
def pick_subject(subject:str):
    global subject_list
    if subject == subject_list[0]: return ["The car's tires screeched as she slammed on the brakes.","This is a pivotal time to produce policy to protect our planet.","What is the most important thing in the world? It is people, it is people, it is people.","He took my pride and my dignity and my hope and my money. He needed to be punished.","The wind whispered through the lonely house.","He was her lighthouse in the storm.","Her hair was like silk.","The shirt was handed down \nTo me by my brother","The scent of pine was carried on the wind; the trees moved from side to side beneath the warm sun.","He felt so guilty; he took a shower hot enough to burn his skin off.","Before you judge me, think — what would you have done in that situation?"], ["onomatopoeia","alliteration","repetition","listing","personification","metaphor","simile","enjambment","sensory language","hyperbole","rhetorical question"]
    elif subject == subject_list[1]: return ["q1", "q2", "q3", "q4", "q5"], ["a1", "a2", "a3", "a4", "a5"]
    else: return [],[]
def calc_score(time:float, points:int) -> int:
    score = (points * 1000) / (time + 1)
    score = round(score)
    return score
def quiz(questions:list, answers:list):
    multichoice_options = answers.copy()
    score = 0
    question_num = 1
    time_start = time.time()
    for x in range(0, len(questions)):
        number = random.randint(0, (len(questions) - 1))
        print(f"(Question {question_num}/{len(multichoice_options)}) What is the following:")
        print(questions[number])
        options = []
        for j in range(0, 3):
            cannot_add = True
            while cannot_add == True:
                add_item = multichoice_options[random.randint(0, (len(multichoice_options) - 1))]
                if add_item != answers[number] and add_item not in options:
                    options.append(add_item)
                    cannot_add = False
        options.append(answers[number])
        random.shuffle(options)
        print("\nIt could be: \n")
        for i in range(0, len(options)):
            word = options[i]
            word = word.capitalize()
            print(word)
        answer = input("\n>>> ")
        answer = answer.lower()
        answer = answer.strip()
        if answer == answers[number]:
            print("\nYou got it correct!!\n")
            score += 1
        else: print(f"\nIncorrect, the answer was {answers[number]}\n")
        time.sleep(1)
        questions.remove(questions[number])
        answers.remove(answers[number])
        question_num += 1
    time_finish = time.time()
    time_delta = time_finish - time_start
    return score, time_delta
def start_menu() -> int:
    global subject_list
    print("Welcome to the revision game!")
    print("What is your name?")
    name = input(">>> ")
    subject_options = ", ".join(subject_list)
    print("What subject would you like to revise for?")
    print(f"(options: {subject_options})")
    subject = ""
    subject_chosen = False
    while subject_chosen == False:
        subject = input(">>> ")
        subject = subject.strip()
        subject = subject.lower()
        if subject in subject_list: subject_chosen = True
        else:
            print("Please select a valid subject")
            print(f"(options: {subject_list})")
    questions, answers = pick_subject(subject)
    score, time_delta = quiz(questions, answers)
    score = calc_score(time_delta, score)

    return score
while True:
    score = start_menu()
    print(f"You got {score} points!")
    print("Play again?")
    print("(enter = yes; X = no)")
    repeat = input(">>> ")
    if repeat.lower() == "x": break
    else:
        clear_terminal()
        continue