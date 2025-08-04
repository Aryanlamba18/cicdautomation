#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from cicd_automation.crew import CicdAutomation
import os
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")
from dotenv import load_dotenv
load_dotenv()



def run():
    """
    Run the crew.
    """
    inputs = {
        'repo_url':'https://github.com/Aryanlamba18/testpy'
    }
    
    try:
        result = CicdAutomation().crew().kickoff(inputs=inputs)
        print(result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

