
class QuizBrain:

    def __init__(self, question_list):
        self.question_number = 0
        self.question_list = question_list
        self.score = 0


    def next_question(self):
        #######self.question_list is an actual list.##########
        follow_up_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q{self.question_number}: {follow_up_question.text} (True/False)?:")
        self.check_answer(user_answer, follow_up_question.answer)

    def still_has_questions(self):
        return self.question_number < len(self.question_list)


    def check_answer(self,user_answer,correct_answer):
        ### Method 'check_answer' may be 'static' - This means that there is no use of the instance("self.something) in this method or function.###

        #### Always remember to return the results of your method or function in your class, else you console will spit out "Nonetype" in
        ### your main file since you had an empty result  ###

        ### This is why when you were moving to question three it spat out "Nonetype", because you didn't return anything ###
        if user_answer.lower() == correct_answer.lower():
            print("You got it right")
            self.score += 1




        else:
            print("That's wrong")

        print("The correct answer is {}".format(correct_answer))
        print("Your current score is {}/{}".format(self.score, self.question_number))
        print("\n")




































































































































































































