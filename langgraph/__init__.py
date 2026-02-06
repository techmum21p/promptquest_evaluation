"""
LangGraph Agent System for PromptQuest
=======================

A collection of autonomous agents for analyzing user behavior:
- Gaming Detection Agent
- Learning Metrics Agent

All agents use LangGraph with Ollama models for flexibility and OSS integration.
"""

from .agent_state import AgentState, UserAttemptData
from .gaming_agent import GamingDetectionAgent, create_gaming_detection_agent
from .learning_agent import LearningMetricsAgent, create_learning_metrics_agent
from .tools import gaming_tool, learning_tool

__version__ = "1.0.0"
__all__ = [
    "AgentState",
    "UserAttemptData",
    "GamingDetectionAgent",
    "create_gaming_detection_agent",
    "LearningMetricsAgent",
    "create_learning_metrics_agent",
    "gaming_tool",
    "learning_tool",
]