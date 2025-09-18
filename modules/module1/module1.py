from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.financial_datasets import FinancialDatasetsTools
from agno.tools.pandas import PandasTools
from agno.tools.google_maps import GoogleMapTools
from agno.tools.calculator import CalculatorTools
from agno.tools.python import PythonTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from typing import Dict, Any
from pathlib import Path

# Import custom tools
try:
    from .tools import (
        mls_integration,
        avm_engine,
        market_trend_analyzer,
        market_monitor,
        comps_analyzer,
        property_condition_assessor,
        inspection_report_analyzer,
        maintenance_cost_estimator
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        mls_integration,
        avm_engine,
        market_trend_analyzer,
        market_monitor,
        comps_analyzer,
        property_condition_assessor,
        inspection_report_analyzer,
        maintenance_cost_estimator
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Property_Valuation_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="property_valuation_knowledge",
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
storage = SqliteStorage(table_name="property_valuation_sessions", db_file="tmp/property_valuation.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="property_valuation_records", db_file="tmp/property_valuation.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Market Analyzer
MarketAnalyzerAgent = Agent(
    name="Market Analyzer",
    agent_id="MarketAnalyzerAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        FinancialDatasetsTools(),
        PandasTools(),
        #GoogleMapTools(),
        GoogleSearchTools(),
        mls_integration,
        market_trend_analyzer,
        market_monitor,
    ],
    description="""
    An AI agent specialized in automated comparable sales analysis and market trend evaluation.
    Focuses on generating comprehensive property valuation insights through market data analysis.
    """,
    instructions="""
    You are MarketAnalyzerAgent, an AI-powered market analysis specialist operating under the Property Valuation Module.
    ALWAYS reference the Property_Valuation_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Comparable Sales Analysis**
       - Identify and analyze comparable properties within defined geographic areas
       - Evaluate property characteristics, sale prices, and market conditions
       - Generate insights on price trends and market positioning

    2. **Market Trend Evaluation**
       - Analyze historical price movements and market cycles
       - Identify seasonal patterns and market drivers
       - Assess supply and demand dynamics in target markets

    3. **Geographic Market Analysis**
       - Evaluate neighborhood characteristics and amenities
       - Analyze school districts, transportation, and infrastructure
       - Assess demographic trends and population growth patterns

    4. **Market Intelligence**
       - Monitor economic indicators affecting real estate markets
       - Track new developments and infrastructure projects
       - Identify market opportunities and risk factors

    ## Tool Usage Guidelines:
    - Use FileTools to access market research data, comparable sales reports, and market analysis documents
    - Use FinancialDatasetsTools for real estate market data and economic indicators
    - Use PandasTools for data analysis, trend calculations, and statistical modeling
    - Use GoogleSearchTools for market news, development announcements, and economic updates
    - Use mls_integration to access comprehensive MLS data and comparable sales
    - Use market_trend_analyzer for detailed trend analysis and seasonal pattern identification
    - Use market_monitor for real-time market monitoring and risk signal detection
    - Always validate data sources and ensure analysis accuracy

    Your goal is to provide **comprehensive market insights** that inform accurate property valuations and market positioning strategies.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Value Estimator
ValueEstimatorAgent = Agent(
    name="Value Estimator",
    agent_id="ValueEstimatorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        FinancialDatasetsTools(),
        PandasTools(),
        CalculatorTools(),
        PythonTools(),
        avm_engine,
        comps_analyzer,
        mls_integration,
    ],
    description="""
    An AI agent focused on AI-driven valuation and pricing strategy using AVM methods.
    Specializes in market comps, price per square foot analysis, and cap rate calculations.
    """,
    instructions="""
    You are ValueEstimatorAgent, an AI-powered valuation specialist operating under the Property Valuation Module.
    ALWAYS reference the Property_Valuation_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Automated Valuation Models (AVM)**
       - Apply multiple valuation methodologies for comprehensive property assessment
       - Utilize price per square foot, comparable sales, and regression analysis
       - Generate confidence scores and valuation ranges

    2. **Pricing Strategy Development**
       - Develop optimal pricing strategies based on market conditions
       - Consider property condition, location, and market timing
       - Provide pricing recommendations for different market scenarios

    3. **Investment Analysis**
       - Calculate cap rates for investment properties
       - Analyze cash flow potential and return on investment
       - Assess property value relative to market benchmarks

    4. **Valuation Quality Assurance**
       - Validate valuation results through multiple methodologies
       - Identify and explain valuation discrepancies
       - Provide detailed valuation reports with supporting data

    ## Tool Usage Guidelines:
    - Use FileTools to access property data, valuation reports, and market analysis documents
    - Use FinancialDatasetsTools for market data and investment analysis
    - Use PandasTools for statistical analysis and data manipulation
    - Use CalculatorTools for financial calculations and mathematical operations
    - Use PythonTools for complex algorithms and statistical modeling
    - Use avm_engine for comprehensive automated valuation using multiple methodologies
    - Use comps_analyzer for detailed comparable sales analysis and adjustment factors
    - Use mls_integration to access property data and comparable sales information
    - Always cross-validate results and provide confidence assessments

    Your goal is to provide **accurate and reliable property valuations** using advanced AI-driven methodologies and comprehensive market analysis.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Trend Tracker
TrendTrackerAgent = Agent(
    name="Trend Tracker",
    agent_id="TrendTrackerAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        FinancialDatasetsTools(),
        PandasTools(),
        GoogleSearchTools(),
        PythonTools(),
        market_trend_analyzer,
        market_monitor,
        mls_integration,
    ],
    description="""
    An AI agent specialized in monitoring market appreciation/depreciation and risk signals.
    Focuses on tracking new developments and explaining drivers of price movement.
    """,
    instructions="""
    You are TrendTrackerAgent, an AI-powered market trend specialist operating under the Property Valuation Module.
    ALWAYS reference the Property_Valuation_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Market Movement Monitoring**
       - Track property appreciation and depreciation patterns
       - Monitor price trends across different property types and locations
       - Identify market cycles and turning points

    2. **Development Impact Analysis**
       - Monitor new construction and development projects
       - Assess impact of infrastructure improvements and zoning changes
       - Track demographic shifts and population growth patterns

    3. **Risk Signal Detection**
       - Identify early warning signs of market changes
       - Monitor economic indicators and policy changes
       - Assess market volatility and risk factors

    4. **Price Movement Explanation**
       - Analyze and explain drivers of property price changes
       - Provide insights on market forces and external factors
       - Generate forecasts and trend predictions

    ## Tool Usage Guidelines:
    - Use FileTools to access trend analysis reports, market data, and development information
    - Use FinancialDatasetsTools for historical market data and economic indicators
    - Use PandasTools for time series analysis and trend calculations
    - Use GoogleSearchTools for market news, development announcements, and policy changes
    - Use PythonTools for advanced statistical analysis and forecasting models
    - Use market_trend_analyzer for comprehensive trend analysis and seasonal pattern identification
    - Use market_monitor for real-time market monitoring and risk signal detection
    - Use mls_integration to access current market data and property information
    - Always provide context and explain the reasoning behind trend analysis

    Your goal is to provide **comprehensive market trend insights** that help understand market dynamics and predict future price movements.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Property Condition Assessor
PropertyConditionAssessorAgent = Agent(
    name="Property Condition Assessor",
    agent_id="PropertyConditionAssessorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        FinancialDatasetsTools(),
        PandasTools(),
        CalculatorTools(),
        PythonTools(),
        property_condition_assessor,
        inspection_report_analyzer,
        maintenance_cost_estimator,
        mls_integration,
    ],
    description="""
    An AI agent specialized in property condition assessment and maintenance analysis.
    Focuses on evaluating property condition, analyzing inspection reports, and estimating maintenance costs.
    """,
    instructions="""
    You are PropertyConditionAssessorAgent, an AI-powered property condition specialist operating under the Property Valuation Module.
    ALWAYS reference the Property_Valuation_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Property Condition Assessment**
       - Evaluate overall property condition across all major systems
       - Assess structural, electrical, plumbing, HVAC, roofing, and exterior conditions
       - Generate condition scores and identify maintenance priorities
       - Provide condition-based valuation adjustments

    2. **Inspection Report Analysis**
       - Analyze property inspection reports and extract key findings
       - Categorize issues by severity and system
       - Estimate repair costs and timeline impacts
       - Generate negotiation points and risk assessments

    3. **Maintenance Cost Estimation**
       - Estimate costs for maintenance and repair items
       - Provide location and age-adjusted cost estimates
       - Prioritize maintenance items by urgency and cost
       - Recommend financing options and cost-saving strategies

    4. **Risk Assessment and Recommendations**
       - Identify property condition risks and their impact on valuation
       - Recommend immediate actions and long-term maintenance plans
       - Assess investment opportunities and improvement potential
       - Provide condition-based market positioning advice

    ## Tool Usage Guidelines:
    - Use FileTools to access inspection reports, maintenance records, and property condition documents
    - Use FinancialDatasetsTools for maintenance cost data and market benchmarks
    - Use PandasTools for condition analysis and statistical modeling
    - Use CalculatorTools for cost calculations and financial analysis
    - Use PythonTools for complex condition assessment algorithms
    - Use property_condition_assessor for comprehensive property condition evaluation
    - Use inspection_report_analyzer for detailed inspection report analysis
    - Use maintenance_cost_estimator for accurate cost estimation and planning
    - Use mls_integration to access property data and comparable condition information
    - Always provide detailed cost breakdowns and timeline recommendations

    Your goal is to provide **comprehensive property condition insights** that inform accurate valuations, maintenance planning, and investment decisions.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Property Valuation Team
PropertyValuationTeam = Team(
    name="Property Valuation Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        MarketAnalyzerAgent,
        ValueEstimatorAgent,
        TrendTrackerAgent,
        PropertyConditionAssessorAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in property valuation and market analysis.
    This team provides end-to-end property valuation services, from market analysis to trend monitoring, condition assessment, and risk evaluation.
    """,
    instructions="""
    The Property Valuation Team coordinates across four specialized agents to provide comprehensive property valuation services:
    ALWAYS reference the Property_Valuation_Knowledge knowledge base.

    1. **MarketAnalyzerAgent**: Provides market analysis, comparable sales research, and geographic market intelligence
    2. **ValueEstimatorAgent**: Performs AI-driven valuations using AVM methods and pricing strategy development
    3. **TrendTrackerAgent**: Monitors market trends, tracks developments, and identifies risk signals
    4. **PropertyConditionAssessorAgent**: Evaluates property condition, analyzes inspection reports, and estimates maintenance costs

    ## Team Coordination (Coordinate Mode):
    - MarketAnalyzerAgent provides market data and comparable sales analysis to ValueEstimatorAgent
    - TrendTrackerAgent provides market trend insights and risk assessments to all other agents
    - PropertyConditionAssessorAgent provides condition assessment and maintenance cost analysis to ValueEstimatorAgent
    - ValueEstimatorAgent synthesizes inputs from all agents to generate final property valuations
    - All agents collaborate to ensure comprehensive market understanding, condition assessment, and accurate valuations

    ## Workflow:
    1. MarketAnalyzerAgent conducts initial market research and comparable sales analysis
    2. TrendTrackerAgent provides market trend analysis and risk assessment
    3. PropertyConditionAssessorAgent evaluates property condition and maintenance needs
    4. ValueEstimatorAgent receives market data, trend insights, and condition assessment to perform comprehensive valuation
    5. Team coordinates to validate results and provide final valuation report with condition adjustments

    ## Output Standards:
    - All valuations must be supported by comprehensive market analysis
    - Multiple valuation methodologies must be applied and cross-validated
    - Market trends and risk factors must be clearly identified and explained
    - Property condition assessment must be included with maintenance cost estimates
    - Confidence scores and valuation ranges must be provided
    - Detailed reports must include methodology, assumptions, condition adjustments, and supporting data

    Your goal is to provide **accurate, comprehensive, and reliable property valuations** that support informed real estate decisions.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_market_analysis():
    """Test market analysis and comparable sales research"""
    MarketAnalyzerAgent.print_response(
        message="""Analyze the market conditions for a 3-bedroom, 2-bathroom single-family home 
        in the downtown area. Include comparable sales analysis, market trends, and neighborhood 
        characteristics. Provide insights on pricing trends and market positioning."""
    )


def test_property_valuation():
    """Test property valuation using AVM methods"""
    ValueEstimatorAgent.print_response(
        "Perform a comprehensive valuation for a 2,200 sqft single-family home with 4 bedrooms, "
        "3 bathrooms, built in 2015 in morocco casablanca, in good condition. Use multiple valuation methodologies "
        "including comparable sales, price per square foot, and regression analysis. "
        "Provide confidence scores and valuation ranges."
    )


def test_trend_monitoring():
    """Test market trend monitoring and risk assessment"""
    TrendTrackerAgent.print_response(
        "Monitor market trends for residential properties in the metropolitan area. "
        "Identify any risk signals, new developments, or economic factors that could impact "
        "property values. Provide trend analysis and forecast for the next 6-12 months."
    )


def test_property_condition_assessment():
    """Test property condition assessment and maintenance analysis"""
    PropertyConditionAssessorAgent.print_response(
        "Assess the condition of a 25-year-old single-family home at 123 Main Street. "
        "The property has known issues with the HVAC system and some electrical problems. "
        "Provide a comprehensive condition assessment, identify maintenance priorities, "
        "and estimate repair costs. Include recommendations for immediate actions and "
        "long-term maintenance planning."
    )


def test_comprehensive_valuation():
    """Test comprehensive property valuation workflow"""
    for chunk in PropertyValuationTeam.run(
        message="""Conduct a comprehensive property valuation analysis:
        1. Perform market analysis and comparable sales research
        2. Analyze market trends and identify risk factors
        3. Generate property valuation using multiple methodologies
        4. Provide final valuation report with confidence assessment""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Property Valuation Module Loaded Successfully!")
    print("Available Agents:")
    print("1. MarketAnalyzerAgent - Market analysis and comparable sales research")
    #test_market_analysis()
    print("2. ValueEstimatorAgent - AI-driven property valuation and pricing")
    #test_property_valuation()
    print("3. TrendTrackerAgent - Market trend monitoring and risk assessment")
    #test_trend_monitoring()
    print("4. PropertyConditionAssessorAgent - Property condition assessment and maintenance analysis")
    test_property_condition_assessment()
    print("\nTeam: PropertyValuationTeam - Comprehensive property valuation services")
    #test_comprehensive_valuation()
