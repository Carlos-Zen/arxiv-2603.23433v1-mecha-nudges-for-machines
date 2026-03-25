"""
SpecEyes: Accelerating Agentic Multimodal LLMs via Speculative Perception and Planning

Implementation of the paper: 2603.23483v1
"""

from .agent import Agent
from .utils import *

__version__ = "0.1.0"
__author__ = "Auto-generated"
__paper_id__ = "2603.23483v1"

__all__ = [
    "Agent",
    "TaskPlanner",
    "ToolSelector",
    "ChainOfThoughtReasoner",
]
]