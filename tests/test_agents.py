"""
Unit tests for the nutrition agent
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents import BarrierAgent, StrategyAgent, VisionAgent, ProcurementAgent, LearningAgent
from core import Orchestrator

class TestAgents(unittest.TestCase):
    
    def test_barrier_agent(self):
        agent = BarrierAgent()
        barriers = agent.identify_barriers("Riverside School has 240 students, limited budget")
        self.assertIsNotNone(barriers)
        self.assertGreaterEqual(len(barriers), 1)
    
    def test_strategy_agent(self):
        agent = StrategyAgent()
        barriers = {'BARRIER_1': 'Limited budget'}
        plan = agent.create_plan(barriers)
        self.assertIsNotNone(plan)
        self.assertIn('steps', plan)
        self.assertGreaterEqual(len(plan['steps']), 1)
    
    def test_vision_agent(self):
        agent = VisionAgent()
        result = agent.analyze_meal("test.jpg")
        self.assertIsNotNone(result)
        self.assertIn('calories', result)
    
    def test_procurement_agent(self):
        agent = ProcurementAgent()
        availability = agent.check_availability(['rice', 'beans'])
        self.assertIsNotNone(availability)
        self.assertIn('rice', availability)
    
    def test_orchestrator(self):
        orchestrator = Orchestrator()
        result = orchestrator.process_request("Test request")
        self.assertIsNotNone(result)
        self.assertIn('barriers', result)
        self.assertIn('plan', result)

if __name__ == '__main__':
    unittest.main()