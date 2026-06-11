from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

#Code begins here
question_bank = []


for dictionary in question_data:

    question__answer = Question(dictionary["question"], dictionary["correct_answer"])
    question_bank.append(question__answer)

###### Other way for the line question_bank.append(question__answer)#########
    # question_bank.append(question__answer.text)
    # question_bank.append(question__answer.answer)

#print(question_bank)#prints the data objects in the question_bank list.
#############################################################################








#Code tests
current_question = QuizBrain(question_bank)



###################################################################################################################################################
#NB:Whenever a condition can change during a loop, you need to call the function directly in the while loop — not store its result beforehand in a variable.
##################################################################################################################################################


while current_question.still_has_questions():
     current_question.next_question()

if int(current_question.question_number) == 12:
    if current_question.score >= 5:
        print("Congratulations! You passed the Quiz. Now Celebrate")
    else:
        print("Sorry, you didn't pass the quiz")




    print("Your final score is {}/{}".format(current_question.score,current_question.question_number))

     ### On line 42 of this script, this line of code would be useful if the "check_answer" method in the quiz_brain file had a returned value ###
     ### current_question.check_answer(current_question.next_question(),current_question)###
















