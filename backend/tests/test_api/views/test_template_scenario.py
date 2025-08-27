from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from config import get_config
from models import ScenarioConfig

User = get_user_model()
story = """# Scenario Description
Our client, Monday Natural Products GmbH & Co. KG, is a long-established company specializing in the production and distribution of high-quality dietary supplements. In recent years, the company has gained recognition for developing innovative products and establishing strong industry partnerships. To further promote growth and optimize operations, the company has decided to invest in a new Data Warehouse System, which our team has been commissioned to develop. The Data Warehouse System is expected to accelerate data processing, automate data preparation, improve reporting, and support management in strategic decision-making. Our client places great emphasis on continuing to develop and maintain a high-quality IT infrastructure after we deliver the new Data Warehouse System. The final product is thus expected to meet their expectations and be completed with sufficient testing.
The client has prioritized the budgetary aspect to ensure the financial viability and success of the project. It is important to understand that delivering within the budget not only meets our client's expectations but also fosters a potential long-term partnership based on trust and reliability. At the same time, our client needs the Data Warehouse implemented as soon as possible to continue using and developing their own IT systems that will be connected to the Data Warehouse. Until then, they will maintain their business operations with their current fully functional setup."""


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
        self.template_scenario_data = {
            "name": "Datawarehouse Migration KT 1571220",
            "story": story,
            "management_goal": [],
            "question_collections": [],
            "simulation_fragments": [],
            "model_selections": [],
            "score_card": {},
            "events": []
        }

    def test_create_template_scenario(self):
        response = self.client.post(self.url_template_scenario, self.template_scenario_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
