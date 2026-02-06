"""
Gaming Detection Agent using LangGraph
==============================

Uses LangGraph to create an autonomous agent for detecting gaming/cheating patterns
in user behavior data using Ollama models.
"""

from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from .agent_state import AgentState
from .agent_tools import gaming_detection_tool


class GamingDetectionAgent:
    """
    Autonomous agent for detecting gaming/cheating patterns in user behavior.

    Uses LangGraph to orchestrate multi-step analysis with Ollama models.
    """

    def __init__(self, model_name: str = "llama3.2:3b", temperature: float = 0.3):
        """
        Initialize gaming detection agent.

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
            num_ctx=4096,  # Context window size
            num_predict=2048  # Maximum tokens to generate
        )

        # Create graph
        self.graph = self._create_graph()

    def _create_graph(self) -> StateGraph:
        """
        Create the LangGraph workflow for gaming detection.

        Workflow:
        1. Analyze attempt data
        2. Check for gaming signals
        3. Generate verdict
        4. Provide recommendations
        """
        # Define tools
        tools = [gaming_detection_tool]

        # Create prompt template
        system_prompt = """You are an expert AI behavior analyst specializing in gaming/cheating detection.

Your role is to analyze user behavior data and identify suspicious patterns that indicate:
- Automated/scripted submissions
- Score manipulation
- Unnatural learning patterns
- System exploitation

Use the provided tools to analyze the attempt data and provide:
1. A gaming score (0-100)
2. A clear verdict (CONFIRMED GAMING, HIGHLY SUSPICIOUS, SUSPICIOUS, BORDERLINE, LEGITIMATE)
3. The specific signals detected
4. Confidence level
5. Evidence summary
6. Actionable recommendations

Be thorough, objective, and evidence-based in your analysis."""
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{query}\n\nTool outputs: {tool_outputs}")
        ])

        # Define state update functions
        def analyze_attempts(state: AgentState):
            """Step 1: Analyze attempt data for gaming patterns"""
            if not state["attempt_data"]:
                return {"error": "No attempt data provided"}

            # Convert to JSON for tool
            import json
            data_json = json.dumps(state["attempt_data"])

            # Use tool to detect gaming
            result = gaming_detection_tool.invoke({"data_json": data_json, "user_id": state["user_id"]})

            return {
                "gaming_analysis": result,
                "response": f"Analyzing {state['user_id']}'s attempt data for gaming patterns..."
            }

        def evaluate_signals(state: AgentState):
            """Step 2: Evaluate detected signals"""
            if not state["gaming_analysis"]:
                return {"error": "No analysis completed"}

            # Use LLM to evaluate signals and generate verdict
            query = f"Based on this gaming analysis result: {state['gaming_analysis']}\n\n" \
                    f"Provide: gaming_score, verdict, confidence, summary, and recommendations."

            response = self.llm.invoke(query)

            return {
                "gaming_verdict": response.content,
                "response": response.content
            }

        def generate_response(state: AgentState):
            """Step 3: Generate final response"""
            query = f"User: {state['user_id']}\n" \
                    f"Gaming Analysis: {state['gaming_analysis']}\n" \
                    f"Verdict: {state['gaming_verdict']}\n\n" \
                    f"Provide a comprehensive summary and actionable recommendations."

            response = self.llm.invoke(query)

            return {
                "response": response.content,
                "next_action": "Gaming detection complete"
            }

        # Build graph
        workflow = StateGraph(AgentState)

        # Add nodes
        workflow.add_node("analyze_attempts", analyze_attempts)
        workflow.add_node("evaluate_signals", evaluate_signals)
        workflow.add_node("generate_response", generate_response)

        # Add edges
        workflow.set_entry_point("analyze_attempts")
        workflow.add_edge("analyze_attempts", "evaluate_signals")
        workflow.add_edge("evaluate_signals", "generate_response")
        workflow.add_edge("generate_response", END)

        # Compile
        return workflow.compile()

    def run(self, user_id: str, attempt_data: list) -> str:
        """
        Run gaming detection analysis.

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
            "query": f"Analyze gaming patterns for user {user_id}",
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
def create_gaming_detection_agent(model_name: str = "llama3.2:3b") -> GamingDetectionAgent:
    """
    Factory function to create a gaming detection agent.

    Args:
        model_name: Ollama model name (default: llama3.2:3b)

    Returns:
        Configured GamingDetectionAgent instance
    """
    return GamingDetectionAgent(model_name=model_name)


if __name__ == "__main__":
    # Example usage
    agent = create_gaming_detection_agent()

    # Sample attempt data
    sample_data = [
        {
            "ldap_id": "TEST001",
            "username": "testuser",
            "timestamp": "2026-01-15 10:30:00",
            "total_score": 85.0,
            "clarity_score": 20.0,
            "specificity_score": 25.0,
            "structure_score": 25.0,
            "task_alignment_score": 15.0,
            "scenario_id": "a001",
            "user_prompt": "Write a short essay",
            "feedback": "Good",
            "strengths": "Clear structure",
            "improvements": "More specific"
        }
    ]

    # Run analysis
    result = agent.run("TEST001", sample_data)
    print(result)