from django.shortcuts import render
from rest_framework.response import Response

from .models import Question,Student
from .serializers import QuestionSerializer
# Create your views here.
from rest_framework.decorators import api_view
@api_view(['GET'])
def questions(request):
    questions=Question.objects.all()
    serializer=QuestionSerializer(questions,many=True)
    return Response(serializer.data)

@api_view(['GET','POST'])
def has_taken_quiz(request):
    username=request.data.get("username")
    if not username:
        return Response({"error": "Username is required"}, status=400)
    username=username.upper()
    student,created=Student.objects.get_or_create(username=username)
    if student.status=="done":
        return Response({"error":f"{username} has taken the quizz already"},status=403)
    return Response({"message":"Proceed to take your Quiz"})

@api_view(['POST'])
def submit_quiz(request):
    username=request.data.get("username")
    username=username.upper()

    score=request.data.get("score")
    student=Student.objects.get(username=username)
    student.status="done"
    student.score=score
    student.save()
    return Response({"Quiz submitted sucessfully":request.data})
