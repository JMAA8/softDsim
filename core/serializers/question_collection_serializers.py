from rest_framework import serializers

from app.models.question_collection import QuestionCollection
from backend.app.serializers.question_serializers import QuestionSerializer


class QuestionCollectionSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True)

    class Meta:
        model = QuestionCollection
        fields = ("id", "index", "questions", "text")
