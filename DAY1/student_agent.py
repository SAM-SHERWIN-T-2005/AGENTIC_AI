def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "what is ai" in question:
        return "AI stands for Artificial Intelligence. It is the simulation of human intelligence in machines that are programmed to think and learn like humans."

    elif "what is an ai agent" in question:
        return "An AI agent is an autonomous entity that observes its environment, makes decisions, and takes actions to achieve specific goals based on its programming and learning capabilities."
    else:
        return "Sorry, I need more information."


def assignment_exam_agent(question):
    question = question.lower()

    if "assignment" in question:
        return "Check your subject assignment, note the deadline and complete it step by step."
    else:
        return "Prepare unit-wise notes, revise regularly and practise previous exam questions."


def placement_career_agent(question):
    question = question.lower()

    if "career" in question:
        return "Explore careers that match your interests, build relevant skills and seek guidance from mentors."
    else:
        return "Prepare aptitude, Python, communication skills, your resume and interview answers."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    question = user_input.lower()

    if "assignment" in question or "exam" in question:
        response = assignment_exam_agent(user_input)
    elif "placement" in question or "career" in question:
        response = placement_career_agent(user_input)
    else:
        response = student_agent(user_input)

    print("Agent:", response)

#feature1: Multiple specialized agents — handles college timing/AI questions, assignments/exams, and placements/careers.
#feature2: Interactive continuous chat — lets the user repeatedly ask questions until typing
 
#MCQ     
#B. Work toward a goal by observing, deciding and acting
#A. Tool 
#B. Retain relevant previous information
#C. Python
#A. It can plan and take actions using tools

#explanation
#1. Specialized agent – The program has separate functions for student information, assignments/exams, and 
# placement/career questions.

#2. Keyword detection – It converts the question to lowercase and checks keywords such as “timing,” “assignment,
# ” “exam,” “career,” and “placement.”

#3. Agent selection – Based on keywords, the program automatically sends the question to the most suitable agent.

#4. Continuous chat – The program uses a `while` loop to repeatedly accept questions from the user.

#5. Exit feature – Typing “exit” stops the loop and displays “Thank you!”