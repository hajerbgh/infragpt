import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
from tools import get_cpu_metrics, get_recent_logs, apply_remediation, get_instance_status
from prompts import SYSTEM_PROMPT

load_dotenv()

# ── LLM (Groq — gratuit) ──────────────────────────────────────
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

# ── Outils disponibles pour l'agent ──────────────────────────
tools = [
    get_cpu_metrics,
    get_recent_logs,
    apply_remediation,
    get_instance_status,
]

# ── Prompt ReAct ──────────────────────────────────────────────
prompt = hub.pull("hwchase17/react")

# ── Agent ─────────────────────────────────────────────────────
agent = create_react_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=6,
    handle_parsing_errors=True,
)


def run_agent(alert_message: str) -> str:
    """Lance l'agent sur une alerte et retourne le rapport final."""
    result = agent_executor.invoke({
        "input": SYSTEM_PROMPT + "\n\n" + alert_message
    })
    return result.get("output", "Aucune réponse générée")


# ── Test local ────────────────────────────────────────────────
if __name__ == "__main__":
    test_alert = """
    ALERTE : Instance EC2 i-0abc123def456 en état critique.
    CPU à 94% depuis 5 minutes. Service payment-api ne répond plus.
    Analyse et remédie automatiquement.
    """
    rapport = run_agent(test_alert)
    print("\n" + "="*60)
    print("RAPPORT INFRAGPT")
    print("="*60)
    print(rapport)
