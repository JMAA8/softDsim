from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from app.models.template_scenario import TemplateScenario
from app.models.score_card import ScoreCard
from app.models.simulation_fragment import SimulationFragment
from app.models.action import Action
from app.models.simulation_end import SimulationEnd

User = get_user_model()


class StartUserScenarioViewTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.user_data = {
            "username": "testuser",
            "password": "secretpass123",
            "staff": True,
            "is_staff": True
        }
        cls.template_scenario_data = {
            "name": "Test Scenario",
            "story": "A test story for the test scenario",
        }
        cls.management_goal_data = {
            "budget": 250000,
            "duration": 60,
            "easy_tasks": 120,
            "medium_tasks": 250,
            "hard_tasks": 150,
            "tasks_predecessor_p": 0.2,
        }
        cls.config_data = {
            "name": "test_conf_low_stress",
            "stress_weekend_reduction": -0.2,
            "stress_overtime_increase": 0.05,
            "stress_error_increase": 0.02,
            "done_tasks_per_meeting": 50,
            "train_skill_increase_rate": 0.01,
            "cost_member_team_event": 500,
            "randomness": "full"  # 'full', 'semi', 'none'
        }

    def create_and_login_test_account(self):
        User.objects.create_user(**self.user_data)
        self.client.post("/api/login", self.user_data, format="json")

    def setUp(self) -> None:
        self.client = APIClient()
        self.url_start_simulation = "/api/sim/start"
        self.create_and_login_test_account()
        template_response = self.client.post("/api/template-scenario", self.template_scenario_data, format="json")
        config_response = self.client.post("/api/scenario-config", self.config_data, format="json")
        self.management_goal_data["template_scenario"] = template_response.data.get("data").get("id")
        self.client.post("/api/management-goal/", self.management_goal_data, format="json")
        self.response_ids = {
            "template-id": template_response.data.get("data").get("id"),
            "config-id": config_response.data.get("data").get("id")
        }

    def test_start_simulation(self):
        response = self.client.post(self.url_start_simulation, self.response_ids, format="json")
        ScoreCard.objects.create(budget_limit=100, time_limit=100, quality_limit=100, template_scenario_id=1)
        SimulationFragment.objects.create(template_scenario_id=1, index=0, text="Beispieltext")
        SimulationEnd.objects.create(limit=2, limit_type="ge", type="duration", simulation_fragment_id=1)
        Action.objects.create(title="bugfix", simulation_fragment_id=1)
        Action.objects.create(title="meetings", lower_limit=0, upper_limit=5, simulation_fragment_id=1)
        response_2 = self.client.post("/api/sim/next", {
            "type": "START",
            "scenario_id": 1,
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

