"""
Agent Tools for LangGraph
=======================

Wraps existing gaming_detection.py and learning_metrics.py frameworks as LangChain tools.
"""

import pandas as pd
import sys
from typing import List, Dict, Any
from langchain_core.tools import Tool
from pathlib import Path

# Import existing frameworks
sys.path.append(str(Path(__file__).parent.parent))

# We'll use dynamic imports to avoid circular dependencies
import importlib.util


def load_gaming_detector(data_json: str) -> Any:
    """
    Load gaming detector with user data.
    """
    # Parse JSON to DataFrame
    import json
    data = json.loads(data_json)

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Import gaming detection module
    spec = importlib.util.spec_from_file_location(
        "gaming_detection",
        Path(__file__).parent.parent / "gaming_detection_framework" / "gaming_detection.py"
    )
    gaming_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gaming_module)

    return gaming_module.GamingDetector(df, user_id="USER_ANALYSIS")


def analyze_gaming_patterns(data_json: str, user_id: str = "USER_ANALYSIS") -> str:
    """
    Analyze user behavior for gaming/cheating patterns.

    Args:
        data_json: JSON string of user attempt data
        user_id: User identifier

    Returns:
        Analysis results including gaming score, verdict, and detected signals
    """
    try:
        # Load detector
        detector = load_gaming_detector(data_json)

        # Run analysis
        detector.detect_all()

        # Format results
        result = {
            "user_id": user_id,
            "gaming_score": detector.gaming_score,
            "verdict": detector.verdict,
            "confidence": "VERY HIGH" if len(detector.gaming_signals) >= 5 else "MEDIUM" if len(detector.gaming_signals) >= 3 else "LOW",
            "signals_detected": len(detector.gaming_signals),
            "signals_list": detector.gaming_signals,
            "evidence": detector.evidence
        }

        return f"Gaming Analysis for {user_id}:\n" + \
               f"Score: {detector.gaming_score}/100\n" + \
               f"Verdict: {detector.verdict}\n" + \
               f"Signals: {', '.join(detector.gaming_signals)}\n" + \
               f"Confidence: {result['confidence']}\n\n" + \
               f"Evidence: {detector.evidence}"

    except Exception as e:
        return f"Error analyzing gaming patterns: {str(e)}"


def calculate_learning_metrics(data_json: str, user_id: str = "USER_ANALYSIS") -> str:
    """
    Calculate comprehensive learning metrics from user attempt data.

    Args:
        data_json: JSON string of user attempt data
        user_id: User identifier

    Returns:
        Learning metrics including composite score, velocity, mastery, etc.
    """
    try:
        # Parse JSON to DataFrame
        import json
        data = json.loads(data_json)
        df = pd.DataFrame(data)

        # Import learning metrics module
        spec = importlib.util.spec_from_file_location(
            "learning_metrics",
            Path(__file__).parent.parent / "learning_metrics_framework" / "learning_metrics.py"
        )
        learning_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(learning_module)

        # Calculate metrics
        metrics_calculator = learning_module.LearningMetrics(df)
        results = metrics_calculator.calculate_all()

        # Format results
        return f"Learning Metrics for {user_id}:\n" + \
               f"Composite Score: {results['learning_composite_score']}/100\n" + \
               f"Assessment: {results['learning_assessment']}\n" + \
               f"Velocity: {results['learning_velocity_current']}\n" + \
               f"Mastery: {results['mastery_score']}\n" + \
               f"Consistency: {results['consistency_score']}\n" + \
               f"Progression: {results['ceiling_achievement']}\n\n" + \
               f"Details:\n" + \
               f"  - Levels Achieved: {results['levels_achieved']}\n" + \
               f"  - Progression Velocity: {results['level_progression_velocity']}\n" + \
               f"  - Avg Attempts per Level: {results['avg_attempts_per_level']}\n" + \
               f"  - Intra-Level Rates: {results['intra_level_rates']}"

    except Exception as e:
        return f"Error calculating learning metrics: {str(e)}"


# Create LangChain tools
gaming_detection_tool = Tool(
    name="detect_gaming",
    description=(
        "Analyze user behavior data to detect gaming/cheating patterns. "
        "Use this to identify suspicious patterns like superhuman submission rates, "
        "identical prompt spam, unnatural learning curves, etc. Input should be JSON string of user attempts."
    ),
    func=analyze_gaming_patterns
)

learning_metrics_tool = Tool(
    name="calculate_learning_metrics",
    description=(
        "Calculate comprehensive learning metrics from user attempt data. "
        "Use this to assess learning rate, velocity, mastery, consistency, and progression. "
        "Input should be JSON string of user attempts."
    ),
    func=calculate_learning_metrics
)


# Export tools
__all__ = ["gaming_detection_tool", "learning_metrics_tool"]