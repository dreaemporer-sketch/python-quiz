#Declare variables
score=0
starting_number=0
total=11
normal_number=5

# Defining answers for the questions.
atom=["Atomic radius decreases across a period due to stronger nuclear attraction and increases down a group due to added electron shells and shielding.", "Atoms get smaller across a row because the center pulls the outside closer, and they get bigger going down because they add more layers"]
sports=["swimming", "water polo"]
correct_organ=["skin","human skin","animal skin","bird skin"]
correct_shape="obladespheroid"
correct_element=["hydrogen","hydrogen gas"]
CORRECT_VIRUSES = ["bacteriophage", "influenza"]
CO2_RELEASE_ANSWER = ["it will make the solution fuzz","fuzzing","fuzz"]
SATELLITE_IMPACTS = [
    "it would significantly affect the behavior of a satellite in orbit.",
    "the radius will decrease"
]
correct_flowers=["Areca Palm", "Snake Plant", "Aloe Vera", "Peace Lily"]
options={
    "bacteriophage",
    "influenza",
    "Chrysanthemum",
    "Peonies"
}
option={
    "chrysanthemum",
    "begonia",
    "Helianthus annuus",
    "freesla",
}
fun_time={
    "soccer":1,
    "cricket":2,
    "basketball":3,
    "swimming":4,
    "water polo":5,
}
questions = [
    f"what are the 2 virus types??{options}",
    f"Guess which sport involves water?{fun_time}",
    "How would the behavior of a satellite change if Earth's gravity were to decrease by 10%?",
    f"Please guess which one is a flower in these choices.{option}",
    f"What is the role of chlorophyll in photosynthesis, and why is it important for plants?",
    f"What plant gives oxygen 24/7?{correct_flowers}",
    "What shape is Earth in?",
    "What is the largest organ in your body?",
    "Why does atomic radius decrease across a period and increase down a group in the periodic table?",
    "What is the first element?",
    "How would you know if carbon dioxide is released when reacted?"
]
chlorophyll = {
    "the chlorophyll absorbs light for photosynthesis, it converts carbon dioxide and water into glucose and oxygen": "Answer 1",
    "the chlorophyll absorbs light for photosynthesis and it converts carbon dioxide and water into glucose and oxygen": "Answer 2",
    "the chlorophyll absorbs light energy and the carbon dioxide and water is converted into glucose and oxygen": "Answer 3",
    "food": "Answer 4",
    "Chlorophyll absorbs light energy for photosynthesis, converting carbon dioxide and water into glucose and oxygen, which is essential for plant growth and survival.": "Answer 5"
}
# Define the corresponding answers
correct_answers = [
    CORRECT_VIRUSES,  # Question 1
    sports,  # Question 2
    SATELLITE_IMPACTS,  # Question 3
    option,  # Question 4
    chlorophyll,  # Question 5
    correct_flowers,  # Question 6
    correct_shape,  # Question 7
    correct_organ,  # Question 8
    atom,  # Question 9
    correct_element,  # Question 10
    CO2_RELEASE_ANSWER  # Question 11
]
#Output to the Users
print("welcome to my quiz"),
print("please type in your answer")
question_number = 1

for question in questions:
    print(f"Question {question_number}: {question}")
    user_answer = input("your answer:").lower().strip()
    if user_answer in [answer.lower().strip() for answer in correct_answers[question_number - 1]]:#answer in correct answer
        score += 1
        print("you got it right!")
    else:
        print("you got it wrong!")
    print(f"your current score {score}")
    question_number += 1

if score < normal_number:
    print("you lose, better luck next time")
else:
    print("you won,Congratulations, you did great!")