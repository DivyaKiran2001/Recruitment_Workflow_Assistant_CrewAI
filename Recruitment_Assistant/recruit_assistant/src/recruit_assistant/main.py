#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from recruit_assistant.crew import RecruitAssistant

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    print("=== Recruitment Workflow Assistant ===\n")

    # Get job details from user input
    job_title = input("Enter the job title: ").strip()
    required_skills = input("Enter required skills (comma-separated): ").strip()
    location = input("Enter candidate location (optional): ").strip()

    if not job_title or not required_skills:
        print("Job title and required skills are required. Exiting.")
        return

    inputs = {
        "job_title": job_title,
        "required_skills": [skill.strip() for skill in required_skills.split(",")],
        "location": location
    }
    
    try:
        RecruitAssistant().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        RecruitAssistant().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        RecruitAssistant().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        RecruitAssistant().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
