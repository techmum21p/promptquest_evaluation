"""
LangChain Tools for PromptQuest Agents
====================

Wraps the existing gaming_detection.py and learning_metrics.py frameworks as LangChain tools.
"""

import json
import pandas as pd
from typing import TypedDict, List, Dict, Any, Union
from langchain_core.tools import Tool

# Import existing frameworks
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from gaming_detection_framework.gaming_detection import GamingDetector
from learning_metrics_framework.learning_metrics import LearningMetrics

class AttemptDataInput(TypedDict):
    """Input structure for attempt data"""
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

def parse_attempt_data(attempt_list: List[Dict[str, Any]]) -> pd.DataFrame:
    """
    Convert a list of attempt data dictionaries to a pandas DataFrame.

    Args:
        attempt_list: List of attempt data dictionaries

    Returns:
        DataFrame with attempt data
    """
    df = pd.DataFrame(attempt_list)
    return df

def create_gaming_detection_tool():
    """
    Create a LangChain tool for gaming detection.

    This tool analyzes user attempt data to detect gaming/cheating patterns.
    """
    def detect_gaming(attempt_data_json: str) -> str:
        """
        Detect gaming patterns in user attempt data.

        Args:
            attempt_data_json: JSON string of attempt data

        Returns:
            Gaming analysis results with verdict and confidence
        """
        try:
            import json
            attempt_data = json.loads(attempt_data_json)

            # Convert to DataFrame
            df = parse_attempt_data(attempt_data)

            # Initialize gaming detector
            detector = GamingDetector(df, user_id=attempt_data[0]['ldap_id'])

            # Run detection
            detector.detect_all()

            # Prepare results
            result = {
                'gaming_score': detector.gaming_score,
                'verdict': detector.verdict,
                'confidence': 'VERY HIGH' if len(detector.gaming_signals) >= 5 else
                              'HIGH' if len(detector.gaming_signals) >= 3 else
                              'MEDIUM' if len(detector.gaming_signals) >= 2 else
                              'LOW',
                'signals_detected': len(detector.gaming_signals),
                'signals': detector.gaming_signals,
                'evidence': detector.evidence
            }

            return f"""
GAMING DETECTION ANALYSIS
==========================

User: {detector.user_id}
Gaming Score: {detector.gaming_score}/100
Verdict: {detector.verdict}
Confidence: {result['confidence']}

Signals Detected: {len(detector.gaming_signals)}/7
{', '.join(detector.gaming_signals) if detector.gaming_signals else 'None'}

Key Evidence:
{format_evidence(detector.evidence)}

Recommendation: {get_recommendation(detector.verdict, len(detector.gaming_signals))}
"""

        except Exception as e:
            return f"Error in gaming detection: {str(e)}"

    return Tool(
        name="detect_gaming",
        description="Detect gaming and cheating patterns in user attempt data. Input is a JSON array of attempt data objects with fields: ldap_id, username, timestamp, total_score, clarity_score, specificity_score, structure_score, task_alignment_score, scenario_id, user_prompt, feedback, strengths, improvements.",
        func=detect_gaming
    )

def create_learning_metrics_tool():
    """
    Create a LangChain tool for learning metrics calculation.

    This tool calculates comprehensive learning metrics from user attempt data.
    """
    def calculate_learning_metrics(attempt_data_json: str) -> str:
        """
        Calculate learning metrics for a user.

        Args:
            attempt_data_json: JSON string of attempt data

        Returns:
            Learning metrics analysis with scores and assessments
        """
        try:
            import json
            attempt_data = json.loads(attempt_data_json)

            # Convert to DataFrame
            df = parse_attempt_data(attempt_data)

            # Initialize learning metrics calculator
            calculator = LearningMetrics(df)

            # Calculate all metrics
            metrics = calculator.calculate_all()

            # Prepare results
            learning_score = metrics.get('learning_composite_score', 0)
            learning_assessment = get_learning_assessment(learning_score)

            result = {
                'learning_score': learning_score,
                'assessment': learning_assessment,
                'velocity': metrics.get('learning_velocity_current'),
                'efficiency': metrics.get('learning_efficiency'),
                'mastery_score': metrics.get('mastery_score'),
                'consistency': metrics.get('consistency_score'),
                'ceiling': metrics.get('ceiling_achievement'),
                'retention': metrics.get('retention_score'),
                'progression': metrics.get('level_progression_velocity'),
                'intra_level_rates': metrics.get('intra_level_rates')
            }

            return f"""
LEARNING METRICS ANALYSIS
==========================

User: {df['ldap_id'].iloc[0] if len(df) > 0 else 'Unknown'}
Learning Score: {learning_score}/100
Assessment: {learning_assessment}

Key Metrics:
- Learning Velocity: {result['velocity']}
- Learning Efficiency: {result['efficiency']}
- Mastery Score: {result['mastery_score']}
- Consistency: {result['consistency']}
- Ceiling Achievement: {result['ceiling']}
- Retention Score: {result['retention']}
- Progression Velocity: {result['progression']}

Intra-Level Learning Rates: {result['intra_level_rates']}

Recommendation: {get_learning_recommendation(learning_score, learning_assessment)}
"""

        except Exception as e:
            return f"Error in learning metrics calculation: {str(e)}"

    return Tool(
        name="calculate_learning_metrics",
        description="Calculate comprehensive learning metrics including composite score, velocity, efficiency, mastery, and progression for user attempt data. Input is a JSON array of attempt data objects with fields: ldap_id, username, timestamp, total_score, clarity_score, specificity_score, structure_score, task_alignment_score, scenario_id, user_prompt, feedback, strengths, improvements.",
        func=calculate_learning_metrics
    )

def format_evidence(evidence_dict: Dict) -> str:
    """Format evidence dictionary for output."""
    formatted = []
    for key, value in evidence_dict.items():
        formatted.append(f"  • {key}: {value}")
    return "\n".join(formatted)

def get_recommendation(verdict: str, signal_count: int) -> str:
    """Get recommendation based on gaming verdict and signal count."""
    if verdict == "CONFIRMED GAMING":
        return "IMMEDIATE ACTION REQUIRED: Suspend account and conduct full review"
    elif verdict == "HIGHLY SUSPICIOUS":
        return "MANUAL REVIEW: Investigate user behavior patterns"
    elif verdict == "SUSPICIOUS":
        return "MONITOR CLOSELY: Watch for further suspicious activity"
    elif verdict == "LEGITIMATE":
        if signal_count >= 3:
            return "LEGITIMATE HIGH PERFORMANCE: Recognize and reward exceptional learning"
        else:
            return "NORMAL BEHAVIOR: Continue monitoring for anomalies"
    else:
        return "NO ACTION: Continue standard monitoring"

def get_learning_assessment(score: float) -> str:
    """Get learning assessment label based on score."""
    if score >= 80:
        return "Exceptional Learner"
    elif score >= 60:
        return "Advanced Learner"
    elif score >= 40:
        return "Moderate Learner"
    elif score >= 20:
        return "Slow Learner"
    else:
        return "Struggling Learner"

def get_learning_recommendation(score: float, assessment: str) -> str:
    """Get recommendation based on learning score and assessment."""
    if assessment == "Exceptional Learner":
        return "EXCELLENT: Encourage knowledge sharing and leadership"
    elif assessment == "Advanced Learner":
        return "GOOD: Provide advanced challenges and opportunities"
    elif assessment == "Moderate Learner":
        return "CONTINUE: Offer targeted support and resources"
    elif assessment == "Slow Learner":
        return "INTERVENTION: Provide additional support and coaching"
    else:
        return "SUPPORT: Monitor progress and provide encouragement"

# Create tools
gaming_tool = create_gaming_detection_tool()
learning_tool = create_learning_metrics_tool()

if __name__ == "__main__":
    # Test the tools
    print("Testing LangChain tools...")

    # Sample data
    sample_data = [{
        'ldap_id': 'TEST001',
        'username': 'testuser',
        'timestamp': '2024-01-15 10:30:00',
        'total_score': 85.5,
        'clarity_score': 20.0,
        'specificity_score': 20.0,
        'structure_score': 22.5,
        'task_alignment_score': 23.0,
        'scenario_id': 'a101',
        'user_prompt': 'Test prompt',
        'feedback': 'Good job',
        'strengths': 'Clear structure',
        'improvements': 'Add more detail'
    }]

    print("\n1. Gaming Detection Tool:")
    result = gaming_tool.func(json.dumps(sample_data))
    print(result[:500] + "...")

    print("\n2. Learning Metrics Tool:")
    result = learning_tool.func(json.dumps(sample_data))
    print(result[:500] + "...")

    print("\nTools created successfully!")