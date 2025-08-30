from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from pathlib import Path
import json

from models import TemplateScenario

User = get_user_model()
story = """A test story for the test scenario"""


class TemplateScenarioViewTest(TestCase):

    def create_and_login_test_account(self):
        self.user_data = {
            "username": "testuser",
            "password": "secretpass123",
            "staff": True,
            "is_staff": True
        }
        User.objects.create_user(**self.user_data)
        self.client.post("/api/login", self.user_data, format="json")

    def setUp(self) -> None:
        self.client = APIClient()
        self.url_template_scenario = "/api/template-scenario"
        self.create_and_login_test_account()

    @classmethod
    def setUpTestData(cls):
        json_path = Path(__file__).with_name("test_data.json")
        with json_path.open("r", encoding="utf-8") as f:
            payload = json.load(f)

        cls.login_data = payload.get("login", {})
        cls.management_goal = payload.get("management_goal", {})
        cls.template_scenario_data = {
            "name": "Test Scenario",
            "story": story,
            "management_goal": payload.get("management_goal", {}),
            "question_collections": [],
            "simulation_fragments": [],
            "model_selections": [],
            "score_card": {},
            "events": []
        }

    def create_test_template_scenario(self):
        return self.client.post(self.url_template_scenario, self.template_scenario_data, format="json")

    def test_create_template_scenario(self):
        response = self.create_test_template_scenario()
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_template_scenario(self):
        self.create_test_template_scenario()
        template_scenario = TemplateScenario.objects.get(name="Test Scenario")
        response = self.client.get(self.url_template_scenario + "/" + str(template_scenario.id), format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data.get("id"), template_scenario.id)

    def test_change_template_scenario_attributes(self):
        self.create_test_template_scenario()
        template_scenario = TemplateScenario.objects.get(name="Test Scenario")
        response = self.client.patch(self.url_template_scenario + "/" + str(template_scenario.id), {
            "name": "Test Scenario 2",
            "story": "Changed test story"
        }, format="json")
        changed_template_scenario = TemplateScenario.objects.get(id=template_scenario.id)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(changed_template_scenario.name, "Test Scenario 2")
        self.assertEqual(changed_template_scenario.story, "Changed test story")
