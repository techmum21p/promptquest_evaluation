"""
Learning Metrics Agent using LangGraph
==============================

Uses LangGraph to create an autonomous agent for calculating learning metrics
from user behavior data using Ollama models.
"""

from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from .agent_state import AgentState
from .agent_tools import learning_metrics_tool


class LearningMetricsAgent:
    """
    Autonomous agent for calculating learning metrics from user behavior.

    Uses LangGraph to orchestrate multi-step analysis with Ollama models.
    """

    def __init__(self, model_name: str = "llama3.2:3b", temperature: float = 0.4):
        """
        Initialize learning metrics agent.

        Args:
            model_name: Ollama model name (e.g., "llama3.2:3b", "llama3.1", "mistral")
            temperature: Model temperature for creativity (0.0 = deterministic, 1.0 = creative)
        """
        self.model_name = model_name
        self.temperature = temperature

        # Initialize Ollama model
        self.llm = ChatOllama(
            model=model_name,
            temperature=temperature,
            num_ctx=4096,
            num_predict=2048
        )

        # Create graph
        self.graph = self._create_graph()

    def _create_graph(self) -> StateGraph:
        """
        Create the LangGraph workflow for learning metrics calculation.

        Workflow:
        1. Analyze attempt data
        2. Calculate learning metrics
        3. Evaluate learning progress
        4. Provide recommendations
        """
        # Define tools
        tools = [learning_metrics_tool]

        # Create prompt template
        system_prompt = """You are an expert educational data analyst specializing in learning metrics.

Your role is to analyze user learning patterns and calculate comprehensive learning metrics including:
- Learning velocity (rate of improvement)
- Learning efficiency (improvement per attempt)
- Mastery indicators (consistency, ceiling achievement)
- Learning retention
- Level progression rate

Use the provided tools to analyze attempt data and provide:
1. Composite learning score (0-100)
2. Learning assessment label (Exceptional, Advanced, Moderate, Slow, Struggling)
3. Key metrics breakdown
4. Progression analysis
5. Recommendations for improvement

Be data-driven, insightful, and provide actionable guidance."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{query}\n\nTool outputs: {tool_outputs}")
        ])

        # Define state update functions
        def analyze_attempts(state: AgentState):
            """Step 1: Analyze attempt data for learning patterns"""
            if not state["attempt_data"]:
                return {"error": "No attempt data provided"}

            # Convert to JSON for tool
            import json
            data_json = json.dumps(state["attempt_data"])

            # Use tool to calculate metrics
            result = learning_metrics_tool.invoke({"data_json": data_json, "user_id": state["user_id"]})

            return {
                "learning_analysis": result,
                "response": f"Calculating learning metrics for {state['user_id']}..."
            }

        def evaluate_progress(state: AgentState):
            """Step 2: Evaluate learning progress"""
            if not state["learning_analysis"]:
                return {"error": "No analysis completed"}

            # Use LLM to evaluate progress and generate assessment
            query = f"Based on this learning analysis result: {state['learning_analysis']}\n\n" \
                    f"Provide: learning_score, learning_assessment, composite_score, " \
                    f"key_insights, and improvement_recommendations."

            response = self.llm.invoke(query)

            return {
                "learning_assessment": response.content,
                "response": response.content
            }

        def generate_response(state: AgentState):
            """Step 3: Generate final response with actionable insights"""
            query = f"User: {state['user_id']}\n" \
                    f"Learning Analysis: {state['learning_analysis']}\n" \
                    f"Assessment: {state['learning_assessment']}\n\n" \
                    f"Provide a comprehensive summary of learning progress, " \
                    f"highlight achievements, and suggest specific actions."

            response = self.llm.invoke(query)

            return {
                "response": response.content,
                "next_action": "Learning metrics complete"
            }

        # Build graph
        workflow = StateGraph(AgentState)

        # Add nodes
        workflow.add_node("analyze_attempts", analyze_attempts)
        workflow.add_node("evaluate_progress", evaluate_progress)
        workflow.add_node("generate_response", generate_response)

        # Add edges
        workflow.set_entry_point("analyze_attempts")
        workflow.add_edge("analyze_attempts", "evaluate_progress")
        workflow.add_edge("evaluate_progress", "generate_response")
        workflow.add_edge("generate_response", END)

        # Compile
        return workflow.compile()

    def run(self, user_id: str, attempt_data: list) -> str:
        """
        Run learning metrics calculation.

        Args:
            user_id: User identifier
            attempt_data: List of user attempt data dictionaries

        Returns:
            Analysis results and recommendations
        """
        # Initialize state
        initial_state = {
            "user_id": user_id,
            "attempt_data": attempt_data,
            "query": f"Calculate learning metrics for user {user_id}",
            "gaming_analysis": None,
            "gaming_score": None,
            "gaming_verdict": None,
            "gaming_signals": None,
            "learning_analysis": None,
            "learning_score": None,
            "learning_assessment": None,
            "learning_metrics": None,
            "response": "",
            "next_action": None,
            "error": None
        }

        # Run graph
        result = self.graph.invoke(initial_state)

        return result["response"]


# Factory function
def create_learning_metrics_agent(model_name: str = "llama3.2:3b") -> LearningMetricsAgent:
    """
    Factory function to create a learning metrics agent.

    Args:
        model_name: Ollama model name (default: llama3.2:3b)

    Returns:
        Configured LearningMetricsAgent instance
    """
    return LearningMetricsAgent(model_name=model_name)


if __name__ == "__main__":
    # Example usage
    agent = create_learning_metrics_agent()

    # Sample attempt data
    sample_data = [
        {
            "ldap_id": "TEST002",
            "username": "learninguser",
            "timestamp": "2026-01-15 10:30:00",
            "total_score": 75.0,
            "clarity_score": 18.0,
            "specificity_score": 20.0,
            "structure_score": 22.0,
            "task_alignment_score": 15.0,
            "scenario_id": "a001",
            "user_prompt": "Write a short essay",
            "feedback": "Good",
            "strengths": "Clear structure",
            "improvements": "More specific"
        },
        {
            "ldap_id": "TEST002",
            "username": "learninguser",
            "timestamp": "2026-01-15 11:15:00",
            "total_score": 82.0,
            "clarity_score": 20.0,
            "specificity_score": 22.0,
            "structure_score": 23.0,
            "task_alignment_score": 17.0,
            "scenario_id": "a002",
            "user_prompt": "Write a technical report",
            "feedback": "Excellent",
            "strengths": "Very specific",
            "improvements": "None"
        },
        {
            "ldap_id": "TEST002",
            "username": "learninguser",
            "timestamp": "2026-01-15 12:00:00",
            "total_score": 88.0,
            "clarity_score": 22.0,
            "specificity_score": 23.0,
            "structure_score": 24.0,
            "task_alignment_score": 19.0,
            "scenario_id": "a003",
            "user_prompt": "Write a persuasive essay",
            "feedback": "Great job",
            "strengths": "Strong task alignment",
            "improvements": "More concise"
        }
    ]

    # Run analysis
    result = agent.run("TEST002", sample_data)
    print(result)