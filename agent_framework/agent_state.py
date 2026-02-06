"""
Agent State Management for LangGraph
Defines the shared state between gaming and learning agents
"""

from typing import TypedDict, Optional, List, Dict, Any
from datetime import datetime


class AgentState(TypedDict):
    """Shared state between agents"""
    # Input data
    user_data: Optional[Dict[str, Any]]  # User attempt data
    ldap_id: Optional[str]  # User identifier

    # Gaming Detection Output
    gaming_result: Optional[Dict[str, Any]]
    gaming_score: Optional[float]
    is_gaming: Optional[bool]
    gaming_signals: Optional[List[str]]
    gaming_verdict: Optional[str]

    # Learning Metrics Output
    learning_result: Optional[Dict[str, Any]]
    learning_score: Optional[float]
    learning_label: Optional[str]
    learning_components: Optional[Dict[str, float]]

    # Combined Output
    combined_report: Optional[Dict[str, Any]]
    overall_status: Optional[str]
    recommendation: Optional[str]

    # Metadata
    timestamp: str
    error_message: Optional[str]
    agent_status: Optional[str]  # 'pending', 'completed', 'failed'


class UserAttemptData(TypedDict):
    """User attempt data structure"""
    ldap_id: str
    username: str
    timestamp: datetime
    total_score: float
    scenario_id: str
    user_prompt: str
    clarity_score: Optional[float]
    specificity_score: Optional[float]
    structure_score: Optional[float]
    task_alignment_score: Optional[float]
    feedback: str
    strengths: str
    improvements: str