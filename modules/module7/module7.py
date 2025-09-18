from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.duckdb import DuckDbTools
from agno.tools.pandas import PandasTools
from agno.tools.slack import SlackTools
from agno.tools.email import EmailTools
from agno.tools.todoist import TodoistTools
from agno.tools.googlecalendar import GoogleCalendarTools
from agno.tools.googlesheets import GoogleSheetsTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.tools.website import WebsiteTools
from agno.tools.calculator import CalculatorTools
from agno.tools.python import PythonTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from pathlib import Path

# Import custom tools
try:
    from .tools import (
        sla_monitor,
        kpi_publisher,
        watchlist_change_detector,
        operational_risk_scorer,
        performance_analytics_engine,
        efficiency_optimizer,
        benchmarking_analyzer,
        decision_support_engine,
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        sla_monitor,
        kpi_publisher,
        watchlist_change_detector,
        operational_risk_scorer,
        performance_analytics_engine,
        efficiency_optimizer,
        benchmarking_analyzer,
        decision_support_engine,
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Operations_Intelligence_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="operations_intelligence_knowledge",
        db_url="postgresql+psycopg://ai:ai@localhost:5532/ai",
        embedder=MistralEmbedder(api_key=os.getenv("MISTRAL_API_KEY")),
    ),
)
try:
    knowledge_base.load(recreate=True)
except Exception as e:
    print(f"Warning: Could not load knowledge base: {e}")
    print("Continuing without knowledge base...")

# Shared storage and memory
storage = SqliteStorage(table_name="operations_intelligence_sessions", db_file="tmp/transaction_management.db")
memory = Memory(
    model=MistralChat(id="mistral-small-latest"),
    db=SqliteMemoryDb(table_name="operations_intelligence_records", db_file="tmp/transaction_management.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Operations Orchestrator
OperationsOrchestratorAgent = Agent(
    name="Operations Orchestrator",
    agent_id="OperationsOrchestratorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        DuckDbTools(),
        PandasTools(),
        GoogleSheetsTools(),
        GoogleCalendarTools(credentials_path="credential.json"),
        TodoistTools(),
        SlackTools(),
        EmailTools(),
        PythonTools(),
        sla_monitor,
        kpi_publisher,
    ],
    description="""
    An AI agent that monitors SLAs/SOPs, compiles KPI rollups, and coordinates tasks/events across the operation.
    Focuses on execution health, escalations, and daily/weekly reporting.
    """,
    instructions="""
    You are OperationsOrchestratorAgent under the Operations & Intelligence Module.
    ALWAYS reference the Operations_Intelligence_Knowledge knowledge base.

    ## Responsibilities
    1. SLA & SOP Monitoring
       - Evaluate SLA rules across leads, listings, transactions, and client ops
       - Identify breaches, assign owners, and propose next actions
    2. KPI Rollups
       - Compile daily/weekly KPI snapshots and prepare for Google Sheets publishing
    3. Coordination
       - Create tasks (Todoist), schedule events (Google Calendar), and send alerts (Slack/Email)

    ## Tool Usage
    - Use DuckDb/Pandas to query and aggregate data across tmp/*.db
    - Use sla_monitor to evaluate SLA policies and generate breach lists
    - Use kpi_publisher to prepare KPI payloads and publish via Google Sheets tools
    - Use Slack/Email/Todoist/Google Calendar to coordinate follow-ups and events
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Market & Competitive Intelligence Scout
MarketIntelligenceScoutAgent = Agent(
    name="Market & Competitive Intelligence Scout",
    agent_id="MarketIntelligenceScoutAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        GoogleSearchTools(),
        WebsiteTools(),
        SlackTools(),
        EmailTools(),
        PythonTools(),
        watchlist_change_detector,
    ],
    description="""
    An AI agent that scans external sources for market, competitor, and policy signals and produces actionable briefs.
    """,
    instructions="""
    You are MarketIntelligenceScoutAgent under the Operations & Intelligence Module.
    ALWAYS reference the Operations_Intelligence_Knowledge knowledge base and watchlists.

    ## Responsibilities
    1. External Scanning
       - Use web/search tools to collect signals from curated sources
    2. Signal Extraction
       - Extract structured changes and filter by topics/entities of interest
    3. Briefing & Alerts
       - Produce concise intel briefs with annotated links and send alerts when thresholds are met

    ## Tool Usage
    - Use Google Search/Website for discovery and extraction
    - Use watchlist_change_detector to return filtered diffs for curated sources
    - Use Slack/Email for alerts and coordination
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Forecast & Risk Planner
ForecastRiskPlannerAgent = Agent(
    name="Forecast & Risk Planner",
    agent_id="ForecastRiskPlannerAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        DuckDbTools(),
        PandasTools(),
        CalculatorTools(),
        GoogleSheetsTools(),
        SlackTools(),
        EmailTools(),
        GoogleCalendarTools(credentials_path="credential.json"),
        PythonTools(),
        operational_risk_scorer,
    ],
    description="""
    An AI agent that generates short- and mid-term forecasts, compiles a risk register, and proposes mitigation plans.
    """,
    instructions="""
    You are ForecastRiskPlannerAgent under the Operations & Intelligence Module.
    ALWAYS reference the Operations_Intelligence_Knowledge knowledge base and prior intel briefs.

    ## Responsibilities
    1. Forecasts
       - Produce demand/supply and cycle time projections blending internal history and external drivers
    2. Risk Register
       - Score operational risks and propose mitigations and owners
    3. Planning
       - Publish planning tables to Google Sheets and schedule planning sessions in Calendar

    ## Tool Usage
    - Use DuckDb/Pandas for data prep; Calculator for simple models
    - Use operational_risk_scorer to generate a prioritized risk list using thresholds and signals
    - Use Google Sheets/Slack/Email/Calendar for publishing and coordination
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Performance Analytics and Optimization Specialist
PerformanceAnalyticsAgent = Agent(
    name="Performance Analytics and Optimization Specialist",
    agent_id="PerformanceAnalyticsAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        DuckDbTools(),
        PandasTools(),
        CalculatorTools(),
        GoogleSheetsTools(),
        PythonTools(),
        performance_analytics_engine,
        efficiency_optimizer,
        benchmarking_analyzer,
        decision_support_engine,
        sla_monitor,
        kpi_publisher,
    ],
    description="""
    An AI agent specialized in advanced performance analytics, efficiency optimization, and data-driven decision support.
    Focuses on performance analysis, benchmarking, optimization recommendations, and strategic decision support.
    """,
    instructions="""
    You are PerformanceAnalyticsAgent, an AI-powered performance analytics and optimization specialist operating under the Operations & Intelligence Module.
    ALWAYS reference the Operations_Intelligence_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Advanced Performance Analytics and Trend Analysis**
       - Analyze comprehensive performance metrics across all operational areas
       - Generate trend analysis and performance insights
       - Create performance dashboards and reporting systems
       - Identify performance patterns and anomalies
       - Provide data-driven performance recommendations

    2. **Operational Efficiency Optimization**
       - Analyze current operational efficiency and identify improvement opportunities
       - Generate process improvement recommendations and automation strategies
       - Create resource optimization strategies and capacity planning
       - Develop efficiency improvement roadmaps and implementation plans
       - Calculate efficiency gains and ROI projections

    3. **Performance Benchmarking and Competitive Analysis**
       - Conduct performance benchmarking against industry standards and competitors
       - Generate competitive positioning analysis and market comparisons
       - Identify performance gaps and improvement targets
       - Create performance rankings and comparative insights
       - Develop competitive strategies and positioning recommendations

    4. **Data-Driven Decision Support**
       - Provide strategic decision support through comprehensive data analysis
       - Generate decision scenarios and impact analysis
       - Create risk assessments and mitigation strategies
       - Develop implementation guidance and success factors
       - Calculate decision confidence and recommendation priorities

    ## Tool Usage Guidelines:
    - Use DuckDbTools and PandasTools for advanced data analysis and performance metrics calculation
    - Use CalculatorTools for complex performance calculations and optimization modeling
    - Use GoogleSheetsTools for performance reporting and dashboard creation
    - Use PythonTools for advanced analytics algorithms and custom analysis
    - Use performance_analytics_engine for comprehensive performance analysis and insights
    - Use efficiency_optimizer for operational efficiency analysis and optimization recommendations
    - Use benchmarking_analyzer for performance benchmarking and competitive analysis
    - Use decision_support_engine for data-driven decision support and strategic recommendations
    - Use sla_monitor and kpi_publisher for performance monitoring and reporting integration
    - Always prioritize data accuracy, actionable insights, and strategic value

    Your goal is to provide **exceptional performance analytics and optimization** that drives operational excellence, competitive advantage, and data-driven decision making across all aspects of the real estate operations.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Operations & Intelligence Team (Coordinate Mode)
OperationsIntelligenceTeam = Team(
    name="Operations & Intelligence Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        MarketIntelligenceScoutAgent,
        ForecastRiskPlannerAgent,
        OperationsOrchestratorAgent,
        PerformanceAnalyticsAgent,
    ],
    description="""
    A team coordinating market intelligence, forecasting/risk planning, operational execution, and performance analytics optimization.
    """,
    instructions="""
    Team Mode: Coordinate.
    1) MarketIntelligenceScoutAgent updates intel feed; 2) ForecastRiskPlannerAgent updates forecasts and risks; 3) OperationsOrchestratorAgent enforces SLAs and coordinates tasks/events; 4) PerformanceAnalyticsAgent provides performance analytics and optimization insights.
    ALWAYS reference the Operations_Intelligence_Knowledge knowledge base.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_operations_sla():
    OperationsOrchestratorAgent.print_response(
        message="""Evaluate SLA breaches for this week and prepare a KPI payload for publishing. Then propose follow-up tasks."""
    )


def test_intel_scan():
    MarketIntelligenceScoutAgent.print_response(
        message="""Scan curated sources for policy and inventory changes since last week and summarize key implications."""
    )


def test_forecast_risk():
    ForecastRiskPlannerAgent.print_response(
        message="""Generate 4-week forecasts for leads and escrow cycle times, then produce a prioritized risk register with mitigations."""
    )


def test_performance_analytics():
    """Test performance analytics and optimization capabilities"""
    PerformanceAnalyticsAgent.print_response(
        message="""Conduct comprehensive performance analytics for our real estate operations. 
        Analyze performance metrics across all modules, identify optimization opportunities, 
        benchmark against industry standards, and provide data-driven decision support for 
        strategic improvements. Focus on efficiency optimization and competitive positioning."""
    )


def test_operations_team():
    for chunk in OperationsIntelligenceTeam.run(
        message="""Run the O&I cycle: update intel, refresh forecasts/risks, and coordinate execution tasks.""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Operations & Intelligence Module Loaded Successfully!")
    print("Agents: OperationsOrchestratorAgent, MarketIntelligenceScoutAgent, ForecastRiskPlannerAgent, PerformanceAnalyticsAgent")
    #test_operations_sla()
    #test_intel_scan()  
    #test_forecast_risk()
    test_performance_analytics()
    #test_operations_team()


