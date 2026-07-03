from django.shortcuts import render
from .services import ApiServices
#create an object of ApiServices class to use in views.py file
gemini_service = ApiServices()
def text_generator(request):
    context = {}
    prompt=""
    ai_response=""
    if request.method == "POST":
        prompt = request.POST.get("prompt")
        if prompt:
            ai_response =gemini_service.textQuery(prompt)
    context = {"prompt": prompt, "response":ai_response}
    return render(request, "text_generator.html",context)
def generate_quiz(request):
    context = {}

    if request.method == "POST":
        topic = request.POST.get("topic")
        num_questions = request.POST.get("num_questions")
        difficulty = request.POST.get("difficulty")

        if topic and num_questions and difficulty:
            try:
                num_questions = int(num_questions)
                difficulty = int(difficulty)

                # Call the Gemini service
                quiz_data = gemini_service.generate_quiz(topic, num_questions, difficulty)

                # quiz_data = gemini_service.generate_quiz(topic, num_questions, difficulty)

                if quiz_data and hasattr(quiz_data, "questions"):
                    context['quiz_data'] = quiz_data.questions  # list of Question objects
                    context['topic'] = topic
                else:
                    context['error'] = "Quiz data format is invalid."

            except ValueError:
                context['error'] = "Invalid numbers provided for questions or difficulty."
            except Exception as e:
                context['error'] = f"Failed to generate the quiz. Please try again. {e}"

    return render(request, "quiz_generator.html", context)
