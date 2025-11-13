from random import randint, random
from statistics import mean
from typing import List
import numpy as np
from pandas import DataFrame
from app.models.scenario import ScenarioConfig
from app.models.task import Task
from app.models.team import Member, SkillType, Team
from app.models.user_scenario import ScenarioState, UserScenario
from app.src.simulation import simulate
from app.dto.request import SimulationRequest, Workpack
from fast_simulation_framework.wrappers import FastSecenario, FastTasks
from io import StringIO
from softDsim.settings import DEBUG_DIRECTORY
import pandas as pd
from pathlib import Path

# User parameters (Workpacks) for simulations
from fast_simulation_framework.workpacks.wp_only_do_tasks import USERPARAMETERS

# Configuration for simulation runs
RUNS_OF_SIM = 1
CREATE_EVERY_RUN_CSV = 1
OUTPUT_DIR = DEBUG_DIRECTORY


def init_scenario() -> UserScenario:
    """
    Initialize User Scenario, Scenario State, and Team
    """
    us = UserScenario.objects.create()
    state = ScenarioState.objects.create(user_scenario=us)
    team = Team.objects.create(user_scenario=us)
    return us, state, team


def init_config():
    """
    Initialize Scenario Configuration
    """
    try:
        return ScenarioConfig.objects.get(name="fast_sim_config")
    except:
        return ScenarioConfig.objects.create(name="fast_sim_config")


def init_skill_types(is_fixed_mode: bool = False):
    """
    Initialize Team Members (Skill Types) with default parameters.
    If is_fixed_mode is True, use fixed parameters otherwise, use random parameters.
    """

    try:
        s1 = SkillType.objects.get(name="s1").delete()
        s2 = SkillType.objects.get(name="s2").delete()
        s3 = SkillType.objects.get(name="s3").delete()
        s4 = SkillType.objects.get(name="s4").delete()
    except:
        pass

    if is_fixed_mode:
        s1 = SkillType.objects.create(
            name="s1",
            cost_per_day=171,
            throughput=2,
            error_rate=0.06,
            development_quality=25,
            management_quality=10,
        )
        s2 = SkillType.objects.create(
            name="s2",
            cost_per_day=250,
            throughput=3,
            error_rate=0.03,
            development_quality=70,
            management_quality=10,
        )
        s3 = SkillType.objects.create(
            name="s3",
            cost_per_day=184,
            throughput=2,
            error_rate=0.05,
            development_quality=20,
            management_quality=10,
        )
        s4 = SkillType.objects.create(
            name="s4",
            cost_per_day=216,
            throughput=3,
            error_rate=0.03,
            development_quality=50,
            management_quality=10,
        )
        return [s1, s2, s3, s4]
    else:
        s1 = SkillType.objects.create(name="s1", cost_per_day=200)
        s2 = SkillType.objects.create(name="s2", cost_per_day=350)
        s3 = SkillType.objects.create(name="s3", cost_per_day=500)
        s4 = SkillType.objects.create(name="s4", cost_per_day=400)

    return [s1, s2, s3, s4]


def init_members(skill_types):
    """
    Initialize Team Members associated with Skill Types.
    """

    members = []
    for sk in skill_types:
        members.append(Member.objects.create(skill_type=sk, team_id=1))
    return members


def run_simulation(scenario, config, members, tasks, skill_types, rec, UP, UP_n):
    """
    Run a single simulation with given parameters.
    """
    scenario.config = config
    s = FastSecenario(scenario, members, tasks, 1, 1)
    r = SimulationRequest(scenario_id=0, type="SIMULATION", actions=UP)
    simulate(r, s)
    rec.add(s, config, skill_types, UP, UP_n)


def run_continuous_simulation(
    scenario, config, members, tasks, skill_types, rec, UP, UP_n, counter: int
):
    """
    Run a continuous simulation with given parameters.

    :return: Updated scenario after simulation.
    """
    if counter == 0:
        # First run of continuous simulation
        scenario.config = config
        s = FastSecenario(scenario, members, tasks, 1, 1)
        r = SimulationRequest(scenario_id=0, type="SIMULATION", actions=UP)
        simulate(r, s)
        rec.add(s, config, skill_types, UP, UP_n)
        return s
    else:
        r = SimulationRequest(scenario_id=0, type="SIMULATION", actions=UP)
        simulate(r, scenario)
        rec.add(scenario, config, skill_types, UP, UP_n)
        return scenario


def set_config_random(config: ScenarioConfig):
    """
    Scenario Configuration with random parameters.
    Used for generating diverse simulation data.
    """
    config.stress_weekend_reduction = round(random() * 0.8, 2)
    config.stress_overtime_increase = round(random() * 0.25, 2)
    config.stress_error_increase = round(random() * 0.33, 2)
    config.done_tasks_per_meeting = randint(0, 5) * 20
    config.train_skill_increase_rate = round(random() * 0.5, 2)


def set_config_fixed(config: ScenarioConfig):
    """
    Scenario Configuration with fixed parameters.
    Used for testing and debugging.
    """
    config.stress_weekend_reduction = -0.2
    config.stress_overtime_increase = 0.04
    config.stress_error_increase = 0.02
    config.done_tasks_per_meeting = 50
    config.train_skill_increase_rate = 0.1


def set_skill_types_random(skill_types: List[SkillType]):
    """
    Skill Types with random parameters for 3 skill types.
    """
    skill_types[0].throughput = randint(1, 5)
    skill_types[0].error_rate = round(random() * 0.23 + 0.1, 2)
    skill_types[1].throughput = randint(3, 8)
    skill_types[1].error_rate = round(random() * 0.3 + 0.03, 2)
    skill_types[2].throughput = randint(5, 10)
    skill_types[2].error_rate = round(random() * 0.25, 2)
    skill_types[3].throughput = randint(2, 6)
    skill_types[3].error_rate = round(random() * 0.2 + 0.05, 2)


def set_tasks_random(u):
    """
    Tasks with random parameters for generating diverse simulation data.
    """

    TOTAL = 200
    tasks = set()
    for _ in range(int(TOTAL * 0.25)):
        tasks.add(Task(id=randint(0, 9999999999), difficulty=1, user_scenario=u))
    for _ in range(int(TOTAL * 0.5)):
        tasks.add(Task(id=randint(0, 9999999999), difficulty=2, user_scenario=u))
    for _ in range(int(TOTAL * 0.25)):
        tasks.add(Task(id=randint(0, 9999999999), difficulty=3, user_scenario=u))
    return FastTasks(tasks)


def set_tasks_fixed(u_scenario):
    """
    Tasks with fixed parameters for generating consistent simulation data.
    """
    tasks = set()
    for _ in range(125):
        tasks.add(
            Task(id=randint(0, 9999999999), difficulty=1, user_scenario=u_scenario)
        )
    for _ in range(250):
        tasks.add(
            Task(id=randint(0, 9999999999), difficulty=2, user_scenario=u_scenario)
        )
    for _ in range(155):
        tasks.add(
            Task(id=randint(0, 9999999999), difficulty=3, user_scenario=u_scenario)
        )
    return FastTasks(tasks)


def np_record(
    s: FastSecenario,
    config: ScenarioConfig,
    skill_types: List[SkillType],
    workpack: Workpack,
    UP_n,
) -> np.array:
    """
    Create a numpy array record of the simulation state and parameters.
    """
    return np.array(
        [
            config.stress_weekend_reduction,
            config.stress_overtime_increase,
            config.stress_error_increase,
            config.done_tasks_per_meeting,
            config.train_skill_increase_rate,
            skill_types[0].throughput,
            skill_types[0].error_rate,
            skill_types[1].throughput,
            skill_types[1].error_rate,
            skill_types[2].throughput,
            skill_types[2].error_rate,
            skill_types[3].throughput,
            skill_types[3].error_rate,
            UP_n,
            workpack.days,
            workpack.bugfix,
            workpack.unittest,
            workpack.integrationtest,
            workpack.meetings,
            workpack.training,
            workpack.teamevent,
            workpack.salary,
            workpack.overtime,
            s.scenario.state.cost,
            s.scenario.state.day,
            mean([m.efficiency for m in s.members]),
            mean([m.familiarity for m in s.members]),
            mean([m.stress for m in s.members]),
            mean([m.xp for m in s.members]),
            mean([m.motivation for m in s.members]),
            len(s.tasks.accepted()),
            len(s.tasks.rejected()),
            s.tasks.len_tasks(),
            s.tasks.len_tasks_worked_on(),
        ]
    )


class NpRecord:
    """
    Numpy based record for storing simulation results.
    """

    def __init__(self):
        self.data = None

    def add(self, s: FastSecenario, *args):
        if self.data is None:
            self.data = np.array([np_record(s, *args)])
        else:
            self.data = np.vstack((self.data, np.array([np_record(s, *args)])))

    def clear(self):
        self.data = None

    def df(self):
        return DataFrame(
            self.data,
            columns=[
                "c_swr",
                "c_soi",
                "c_sei",
                "c_dtm",
                "c_tsi",
                "s1_thr",
                "s1_err",
                "s2_thr",
                "s2_err",
                "s3_thr",
                "s3_err",
                "s4_thr",
                "s4_err",
                "UP",
                "days",
                "bugfix",
                "unittest",
                "integrationtest",
                "meetings",
                "training",
                "teamevent",
                "salary",
                "overtime",
                "Cost",
                "Day",
                "Eff",
                "Fam",
                "Str",
                "XP",
                "Mot",
                "Acc",
                "Rej",
                "total_tasks",
                "worked_on_tasks",
            ],
        )


def set_members(members: List[Member]):
    """
    Sets more parameters for members.
    """
    for member in members:
        member.familiar_tasks = 0
        member.familiarity = 0
        member.motivation = 0.75
        member.stress = 0.15
        member.xp = 0


def set_scenario(scenario: UserScenario, state: ScenarioState):
    """
    Sets parameters for scenario and state.
    """

    state.cost = 0
    state.day = 0


def fixed_fastsimulation_with_continuous_simulation():
    """
    Fixed fast simulation for generating consistent simulation data.
    It uses fixed parameters for scenario configuration, skill types, and tasks.
    It continues the simulation with each workpack instead of resetting the scenario.
    """
    print("Started fixed fastsimulation with continuous simulation")
    is_simulation_fixed = True
    is_first_run = True
    rec = NpRecord()
    scenario, state, team = init_scenario()
    config = init_config()
    skill_types = init_skill_types(is_simulation_fixed)
    members = init_members(skill_types)
    counter = 0

    for x in range(1, RUNS_OF_SIM + 1):
        set_config_fixed(config)
        for n, UP in enumerate(USERPARAMETERS):

            if is_first_run:
                set_scenario(scenario, state)
                set_members(members)
                tasks = set_tasks_fixed(scenario)
                scenario = run_continuous_simulation(
                    scenario, config, members, tasks, skill_types, rec, UP, n, counter
                )
                is_first_run = False
                counter += 1
            else:
                scenario = run_continuous_simulation(
                    scenario, config, members, tasks, skill_types, rec, UP, n, counter
                )

            # print(f"{len(tasks.done())} \t {mean([m.efficiency for m in members])}")

        if x % CREATE_EVERY_RUN_CSV == 0:
            print(f"{x} of {RUNS_OF_SIM}")
            csv_buffer = StringIO()
            rec.df().to_csv(csv_buffer)

            try:
                OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                print(f"Failed to create output directory {OUTPUT_DIR}: {e}")

            local_filename = (
                OUTPUT_DIR
                / f"softdsim_ID{randint(10000000,99999999)}file{int(x / CREATE_EVERY_RUN_CSV)}.csv"
            )

            try:
                with open(local_filename, "w") as f:
                    f.write(csv_buffer.getvalue())
                print(f"Wrote CSV to {local_filename}")
            except Exception as e:
                print(f"Failed to write CSV to {local_filename}: {e}")

            rec.clear()


def fixed_fastsimulation():
    """
    Fixed fast simulation for generating consistent simulation data.
    It uses fixed parameters for scenario configuration, skill types, and tasks.
    It executes independent simulations for each workpack.
    """
    print("Started fixed fastsimulation")
    is_simulation_fixed = True
    rec = NpRecord()
    scenario, state, team = init_scenario()
    config = init_config()
    skill_types = init_skill_types(is_simulation_fixed)
    members = init_members(skill_types)

    for x in range(1, RUNS_OF_SIM + 1):
        set_config_fixed(config)
        for n, UP in enumerate(USERPARAMETERS):

            set_scenario(scenario, state)
            set_members(members)
            tasks = set_tasks_fixed(scenario)
            run_simulation(scenario, config, members, tasks, skill_types, rec, UP, n)
            print(f"{len(tasks.done())} \t {mean([m.efficiency for m in members])}")

        if x % CREATE_EVERY_RUN_CSV == 0:
            print(f"{x} of {RUNS_OF_SIM}")
            csv_buffer = StringIO()
            rec.df().to_csv(csv_buffer)

            try:
                OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                print(f"Failed to create output directory {OUTPUT_DIR}: {e}")

            local_filename = (
                OUTPUT_DIR
                / f"softdsim_ID{randint(10000000,99999999)}file{int(x / CREATE_EVERY_RUN_CSV)}.csv"
            )

            try:
                with open(local_filename, "w") as f:
                    f.write(csv_buffer.getvalue())
                print(f"Wrote CSV to {local_filename}")
            except Exception as e:
                print(f"Failed to write CSV to {local_filename}: {e}")

            rec.clear()


def random_fastsimulation():
    """
    Random fast simulation for generating diverse simulation data.
    It uses random parameters for scenario configuration, skill types, and tasks.
    It executes independent simulations for each workpack.
    """
    print("Started random fastsimulation")
    is_simulation_fixed = False
    rec = NpRecord()
    scenario, state, team = init_scenario()
    config = init_config()
    skill_types = init_skill_types(is_simulation_fixed)
    members = init_members(skill_types)

    for x in range(1, RUNS_OF_SIM + 1):
        set_config_random(config)
        set_skill_types_random(skill_types)
        for n, UP in enumerate(USERPARAMETERS):

            set_scenario(scenario, state)
            set_members(members)
            tasks = set_tasks_random(scenario)
            run_simulation(scenario, config, members, tasks, skill_types, rec, UP, n)
            print(f"{len(tasks.done())} \t {mean([m.efficiency for m in members])}")

        if x % CREATE_EVERY_RUN_CSV == 0:
            print(f"{x} of {RUNS_OF_SIM}")
            csv_buffer = StringIO()
            rec.df().to_csv(csv_buffer)

            try:
                OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                print(f"Failed to create output directory {OUTPUT_DIR}: {e}")

            local_filename = (
                OUTPUT_DIR
                / f"softdsim_ID{randint(10000000,99999999)}file{int(x / CREATE_EVERY_RUN_CSV)}.csv"
            )

            try:
                with open(local_filename, "w") as f:
                    f.write(csv_buffer.getvalue())
                print(f"Wrote CSV to {local_filename}")
            except Exception as e:
                print(f"Failed to write CSV to {local_filename}: {e}")

            rec.clear()


def csvs_to_excel_sheet():
    """
    Combine all CSV files in the output directory into a single Excel sheet.
    All CSV Files are imported side by side with one blank column between them.
    """
    output_dir = Path(OUTPUT_DIR)
    if not output_dir.exists():
        print(f"No output directory found at {output_dir}, skipping Excel merge.")
        return
    csv_paths = sorted(output_dir.glob("*.csv"))
    if not csv_paths:
        print(f"No CSV files found in {output_dir}, skipping Excel merge.")
        return
    excel_filename = output_dir / "combined_simulation_data.xlsx"

    engines_to_try = ["xlsxwriter", "openpyxl"]
    for engine in engines_to_try:
        try:
            with pd.ExcelWriter(excel_filename, engine=engine) as writer:
                sheet_name = "SimulationData"
                startcol = 0
                for csv_path in csv_paths:
                    try:
                        df = pd.read_csv(csv_path)
                    except Exception as e:
                        print(f"Failed to read {csv_path}: {e}")
                        continue
                    # write each CSV into the same sheet at increasing startcol (side by side)
                    df.to_excel(
                        writer,
                        sheet_name=sheet_name,
                        startrow=0,
                        startcol=startcol,
                        index=False,
                    )
                    startcol += df.shape[1] + 1
            print(f"Combined Excel file created at {excel_filename}")
            return
        except Exception as e:
            print(f"Failed to write Excel with engine '{engine}': {e}")


def run():
    """
    Main function to run different fast simulations.
    1. Fixed fast simulation
    2. Random fast simulation
    3. Fixed fast simulation with continuous simulation

    How to run this script:
    1. Navigate to the backend directory of the project.
    2. Activate the virtual environment
    3. Run the script using Django's runscript command:
        python manage.py runscript fastsim
    """

    # fixed_fastsimulation()
    # random_fastsimulation()
    fixed_fastsimulation_with_continuous_simulation()
    csvs_to_excel_sheet()
