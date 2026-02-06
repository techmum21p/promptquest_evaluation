"""
Example Usage of LangGraph Agents
=====================

Demonstrates how to use the Gaming Detection and Learning Metrics agents.
"""

import json
from langgraph.gaming_agent import create_gaming_detection_agent
from langgraph.learning_agent import create_learning_metrics_agent


def example_gaming_detection():
    """Example: Analyze user for gaming patterns"""
    print("\n" + "="*80)
    print("🎮 GAMING DETECTION AGENT EXAMPLE")
    print("="*80)

    # Create agent
    agent = create_gaming_detection_agent(model_name="llama3.2:3b")

    # Sample data (could be real user data)
    suspicious_data = [
        {
            "ldap_id": "GAMER001",
            "username": "speedrunner",
            "timestamp": "2026-01-15 10:30:00",
            "total_score": 95.0,
            "clarity_score": 24.0,
            "specificity_score": 25.0,
            "structure_score": 25.0,
            "task_alignment_score": 21.0,
            "scenario_id": "a001",
            "user_prompt": "Write a essay about AI ethics",
            "feedback": "Excellent",
            "strengths": "Perfect structure",
            "improvements": "None"
        },
        {
            "ldap_id": "GAMER001",
            "username": "speedrunner",
            "timestamp": "2026-01-15 10:31:00",
            "total_score": 96.0,
            "clarity_score": 25.0,
            "specificity_score": 25.0,
            "structure_score": 25.0,
            "task_alignment_score": 21.0,
            "scenario_id": "a002",
            "user_prompt": "Write a essay about AI ethics",  # Identical prompt!
            "feedback": "Excellent",
            "strengths": "Perfect structure",
            "improvements": "None"
        },
        {
            "ldap_id": "GAMER001",
            "username": "speedrunner",
            "timestamp": "2026-01-15 10:32:00",
            "total_score": 96.0,
            "clarity_score": 25.0,
            "specificity_score": 25.0,
            "structure_score": 25.0,
            "task_alignment_score": 21.0,
            "scenario_id": "a001",
            "user_prompt": "Write a essay about AI ethics",
            "feedback": "Excellent",
            "strengths": "Perfect structure",
            "improvements": "None"
        }
    ]

    # Run analysis
    print("\n🔍 Analyzing user behavior for gaming patterns...")
    result = agent.run("GAMER001", suspicious_data)

    print("\n" + "-"*80)
    print("RESULT:")
    print("-"*80)
    print(result)


def example_learning_metrics():
    """Example: Calculate learning metrics"""
    print("\n" + "="*80)
    print("📚 LEARNING METRICS AGENT EXAMPLE")
    print("="*80)

    # Create agent
    agent = create_learning_metrics_agent(model_name="llama3.2:3b")

    # Sample data showing learning progression
    learning_data = [
        {
            "ldap_id": "LEARNER001",
            "username": "progressive",
            "timestamp": "2026-01-15 10:30:00",
            "total_score": 65.0,
            "clarity_score": 16.0,
            "specificity_score": 17.0,
            "structure_score": 18.0,
            "task_alignment_score": 14.0,
            "scenario_id": "a001",
            "user_prompt": "Write a simple paragraph",
            "feedback": "Good start",
            "strengths": "Clear ideas",
            "improvements": "More detail needed"
        },
        {
            "ldap_id": "LEARNER001",
            "username": "progressive",
            "timestamp": "2026-01-15 11:15:00",
            "total_score": 72.0,
            "clarity_score": 18.0,
            "specificity_score": 19.0,
            "structure_score": 20.0,
            "task_alignment_score": 15.0,
            "scenario_id": "a002",
            "user_prompt": "Write a short essay",
            "feedback": "Good progress",
            "strengths": "Improved structure",
            "improvements": "More specific examples"
        },
        {
            "ldap_id": "LEARNER001",
            "username": "progressive",
            "timestamp": "2026-01-15 12:00:00",
            "total_score": 85.0,
            "clarity_score": 21.0,
            "specificity_score": 22.0,
            "structure_score": 22.0,
            "task_alignment_score": 20.0,
            "scenario_id": "a003",
            "user_prompt": "Write a technical report",
            "feedback": "Excellent progress",
            "strengths": "Strong task alignment",
            "improvements": "Be more concise"
        },
        {
            "ldap_id": "LEARNER001",
            "username": "progressive",
            "timestamp": "2026-01-15 13:30:00",
            "total_score": 92.0,
            "clarity_score": 23.0,
            "specificity_score": 23.0,
            "structure_score": 24.0,
            "task_alignment_score": 22.0,
            "scenario_id": "a004",
            "user_prompt": "Write a persuasive essay",
            "feedback": "Outstanding work",
            "strengths": "Excellent all-around",
            "improvements": "None"
        }
    ]

    # Run analysis
    print("\n📈 Calculating learning metrics...")
    result = agent.run("LEARNER001", learning_data)

    print("\n" + "-"*80)
    print("RESULT:")
    print("-"*80)
    print(result)


def example_combined_analysis():
    """Example: Combined gaming and learning analysis"""
    print("\n" + "="*80)
    print("🤖 COMBINED ANALYSIS EXAMPLE")
    print("="*80)

    # Create both agents
    gaming_agent = create_gaming_detection_agent(model_name="llama3.2:3b")
    learning_agent = create_learning_metrics_agent(model_name="llama3.2:3b")

    # Sample data
    user_data = [
        {
            "ldap_id": "USER123",
            "username": "testuser",
            "timestamp": "2026-01-15 10:30:00",
            "total_score": 78.0,
            "clarity_score": 20.0,
            "specificity_score": 20.0,
            "structure_score": 20.0,
            "task_alignment_score": 18.0,
            "scenario_id": "a001",
            "user_prompt": "Write a brief report",
            "feedback": "Good",
            "strengths": "Clear structure",
            "improvements": "More specific"
        },
        {
            "ldap_id": "USER123",
            "username": "testuser",
            "timestamp": "2026-01-15 11:00:00",
            "total_score": 80.0,
            "clarity_score": 20.0,
            "specificity_score": 20.0,
            "structure_score": 20.0,
            "task_alignment_score": 20.0,
            "scenario_id": "a002",
            "user_prompt": "Write a technical summary",
            "feedback": "Very good",
            "strengths": "Good detail",
            "improvements": "Be more concise"
        },
        {
            "ldap_id": "USER123",
            "username": "testuser",
            "timestamp": "2026-01-15 11:30:00",
            "total_score": 82.0,
            "clarity_score": 21.0,
            "specificity_score": 21.0,
            "structure_score": 20.0,
            "task_alignment_score": 20.0,
            "scenario_id": "a003",
            "user_prompt": "Write an analysis",
            "feedback": "Excellent",
            "strengths": "Strong task alignment",
            "improvements": "None"
        }
    ]

    # Run both analyses
    print("\n🔍 Gaming Detection Analysis...")
    gaming_result = gaming_agent.run("USER123", user_data)

    print("\n📈 Learning Metrics Analysis...")
    learning_result = learning_agent.run("USER123", user_data)

    print("\n" + "-"*80)
    print("GAMING RESULTS:")
    print("-"*80)
    print(gaming_result)

    print("\n" + "-"*80)
    print("LEARNING RESULTS:")
    print("-"*80)
    print(learning_result)


if __name__ == "__main__":
    # Note: Make sure Ollama is running with: ollama serve
    # And models are installed: ollama pull llama3.1

    print("\n" + "🚀"*40)
    print("LANGGRAPH AGENT SYSTEM - EXAMPLE USAGE")
    print("🚀"*40)

    try:
        example_gaming_detection()
        example_learning_metrics()
        example_combined_analysis()

        print("\n" + "="*80)
        print("✅ All examples completed successfully!")
        print("="*80)
        print("\n📝 Note: Make sure Ollama is running and 'llama3.2:3b' model is installed.")
        print("   Run: ollama pull llama3.2:3b")
        print("   Run: ollama serve")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure Ollama is installed and running")
        print("2. Run: ollama serve")
        print("3. Install required model: ollama pull llama3.2:3b")
        print("4. Install dependencies: pip install -r requirements.txt")