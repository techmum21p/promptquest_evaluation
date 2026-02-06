"""
Agent State Definition for LangGraph
======================================

Defines the shared state structure used by both Gaming Detection and Learning Metrics agents.
"""

from typing import TypedDict, List, Optional
from typing_extensions import Annotated
from operator import add

class UserAttemptData(TypedDict):
    """Structure for user attempt data"""
    ldap_id: str
    username: str
    timestamp: str
    total_score: float
    clarity_score: float
    specificity_score: float
    structure_score: float
    task_alignment_score: float
    scenario_id: str
    user_prompt: str
    feedback: str
    strengths: str
    improvements: str

class AgentState(TypedDict):
    """Shared state for LangGraph agents"""
    # User input
    user_id: str
    attempt_data: Optional[List[UserAttemptData]]
    query: str

    # Gaming Detection results
    gaming_analysis: Optional[dict]
    gaming_score: Optional[float]
    gaming_verdict: Optional[str]
    gaming_signals: Optional[List[str]]

    # Learning Metrics results
    learning_analysis: Optional[dict]
    learning_score: Optional[float]
    learning_assessment: Optional[str]
    learning_metrics: Optional[dict]

    # Agent outputs
    response: str
    next_action: Optional[str]
    error: Optional[str]