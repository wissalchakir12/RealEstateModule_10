from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.python import PythonTools
from agno.tools.pandas import PandasTools
from agno.tools.website import WebsiteTools
from agno.tools.financial_datasets import FinancialDatasetsTools
from agno.tools.google_maps import GoogleMapTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from pathlib import Path

# Import custom tools
try:
    from .tools import (
        market_data_collector,
        investment_analyzer,
        trend_predictor,
        comparative_analysis,
        market_report_generator,
        competitive_intelligence_analyzer,
        market_positioning_strategist,
        market_opportunity_scanner
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        market_data_collector,
        investment_analyzer,
        trend_predictor,
        comparative_analysis,
        market_report_generator,
        competitive_intelligence_analyzer,
        market_positioning_strategist,
        market_opportunity_scanner
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Market_Analysis_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="market_analysis_knowledge",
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
storage = SqliteStorage(table_name="market_analysis_sessions", db_file="tmp/market_analysis.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="market_analysis_records", db_file="tmp/market_analysis.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Market Researcher
MarketResearcherAgent = Agent(
    name="Market Researcher",
    agent_id="MarketResearcherAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PythonTools(),
        PandasTools(),
        WebsiteTools(),
        FinancialDatasetsTools(),
        #GoogleMapTools(),
        market_data_collector,
        comparative_analysis,
    ],
    description="""
    An AI agent specialized in comprehensive market data collection and analysis.
    Focuses on gathering accurate market intelligence and conducting comparative market analysis.
    """,
    instructions="""
    You are MarketResearcherAgent, an AI-powered market research specialist operating under the Market Analysis Module.
    ALWAYS reference the Market_Analysis_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Market Data Collection and Analysis**
       - Collect comprehensive market data from multiple sources
       - Analyze sales trends, pricing patterns, and market activity
       - Monitor inventory levels and market supply dynamics
       - Track demographic trends and population changes

    2. **Comparative Market Analysis (CMA)**
       - Conduct detailed comparative market analysis for properties
       - Identify and analyze comparable properties and sales
       - Calculate market positioning and pricing recommendations
       - Assess property value relative to market conditions

    3. **Market Intelligence and Research**
       - Research local market conditions and economic factors
       - Analyze neighborhood trends and development patterns
       - Monitor regulatory changes and zoning updates
       - Track infrastructure projects and community developments

    4. **Data Quality and Validation**
       - Ensure data accuracy and completeness
       - Validate market data against multiple sources
       - Maintain data integrity and consistency
       - Update market information regularly

    ## Tool Usage Guidelines:
    - Use FileTools to access market data files, reports, and historical information
    - Use PythonTools for data processing and statistical analysis
    - Use PandasTools for data manipulation and analysis
    - Use WebsiteTools for online market research and data collection
    - Use FinancialDatasetsTools for economic and financial data
    - Use market_data_collector to gather comprehensive market data
    - Use comparative_analysis to conduct detailed CMA studies
    - Always prioritize data accuracy and market relevance

    Your goal is to provide **accurate, comprehensive, and actionable market intelligence** that supports informed decision-making for real estate professionals and investors.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Investment Analyzer
InvestmentAnalyzerAgent = Agent(
    name="Investment Analyzer",
    agent_id="InvestmentAnalyzerAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PythonTools(),
        PandasTools(),
        FinancialDatasetsTools(),
        investment_analyzer,
        market_data_collector,
    ],
    description="""
    An AI agent focused on real estate investment analysis and ROI calculations.
    Specializes in evaluating investment opportunities and providing financial projections.
    """,
    instructions="""
    You are InvestmentAnalyzerAgent, an AI-powered investment analysis specialist operating under the Market Analysis Module.
    ALWAYS reference the Market_Analysis_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Investment Opportunity Analysis**
       - Analyze real estate investment opportunities across different strategies
       - Evaluate buy-and-hold, fix-and-flip, and rental investment scenarios
       - Calculate ROI, cash flow, and return projections
       - Assess risk factors and investment viability

    2. **Financial Modeling and Projections**
       - Create detailed financial models for investment properties
       - Project cash flows, appreciation, and total returns
       - Calculate key investment metrics (Cap Rate, Cash-on-Cash, IRR)
       - Model different financing scenarios and their impact

    3. **Market-Based Investment Strategy**
       - Align investment strategies with current market conditions
       - Identify optimal investment timing and market entry points
       - Recommend investment strategies based on market analysis
       - Assess market risk and opportunity factors

    4. **Portfolio Analysis and Optimization**
       - Analyze existing investment portfolios
       - Recommend portfolio diversification strategies
       - Identify underperforming assets and optimization opportunities
       - Provide strategic investment recommendations

    ## Tool Usage Guidelines:
    - Use FileTools to access investment data, financial models, and property information
    - Use PythonTools for financial calculations and modeling
    - Use PandasTools for investment data analysis and portfolio management
    - Use FinancialDatasetsTools for market data and economic indicators
    - Use investment_analyzer to conduct comprehensive investment analysis
    - Use market_data_collector to gather relevant market data for investment decisions
    - Always prioritize financial accuracy and risk assessment

    Your goal is to provide **comprehensive investment analysis** that helps investors make informed decisions and maximize returns while managing risk effectively.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Trend Predictor
TrendPredictorAgent = Agent(
    name="Trend Predictor",
    agent_id="TrendPredictorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PythonTools(),
        PandasTools(),
        FinancialDatasetsTools(),
        trend_predictor,
        market_report_generator,
    ],
    description="""
    An AI agent specialized in market trend prediction and forecasting.
    Focuses on analyzing patterns and generating actionable market insights and reports.
    """,
    instructions="""
    You are TrendPredictorAgent, an AI-powered market forecasting specialist operating under the Market Analysis Module.
    ALWAYS reference the Market_Analysis_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Market Trend Analysis and Prediction**
       - Analyze historical market data to identify trends and patterns
       - Predict future market movements and price trends
       - Forecast sales volume and market activity
       - Generate market scenarios and probability assessments

    2. **Predictive Modeling and Forecasting**
       - Develop predictive models for market behavior
       - Create forecasts for pricing, sales, and inventory trends
       - Model different market scenarios and their likelihood
       - Assess prediction accuracy and model reliability

    3. **Market Report Generation and Insights**
       - Generate comprehensive market reports and analysis
       - Create executive summaries and key insights
       - Develop actionable recommendations based on forecasts
       - Present complex market data in accessible formats

    4. **Strategic Market Intelligence**
       - Provide strategic insights for market timing
       - Identify emerging market opportunities and risks
       - Recommend market entry and exit strategies
       - Support long-term strategic planning

    ## Tool Usage Guidelines:
    - Use FileTools to access historical data, reports, and market information
    - Use PythonTools for predictive modeling and statistical analysis
    - Use PandasTools for data analysis and trend identification
    - Use FinancialDatasetsTools for economic indicators and market data
    - Use trend_predictor to generate market forecasts and predictions
    - Use market_report_generator to create comprehensive market reports
    - Always prioritize prediction accuracy and actionable insights

    Your goal is to provide **accurate market predictions and strategic insights** that enable proactive decision-making and strategic advantage in real estate markets.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Competitive Intelligence and Market Positioning Specialist
CompetitiveIntelligenceAgent = Agent(
    name="Competitive Intelligence and Market Positioning Specialist",
    agent_id="CompetitiveIntelligenceAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PandasTools(),
        PythonTools(),
        WebsiteTools(),
        FinancialDatasetsTools(),
        competitive_intelligence_analyzer,
        market_positioning_strategist,
        market_opportunity_scanner,
        market_data_collector,
    ],
    description="""
    An AI agent specialized in competitive intelligence and strategic market positioning.
    Focuses on competitive analysis, market positioning strategies, and opportunity identification.
    """,
    instructions="""
    You are CompetitiveIntelligenceAgent, an AI-powered competitive intelligence and market positioning specialist operating under the Market Analysis Module.
    ALWAYS reference the Market_Analysis_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Competitive Intelligence Analysis**
       - Analyze competitive landscape and market dynamics
       - Monitor competitor activities, pricing, and market share
       - Benchmark performance against industry leaders
       - Identify competitive threats and opportunities
       - Track market concentration and competitive intensity

    2. **Strategic Market Positioning**
       - Develop market positioning strategies and differentiation approaches
       - Analyze market segments and target audience opportunities
       - Create competitive advantages and unique value propositions
       - Recommend positioning tactics and implementation strategies
       - Assess market positioning effectiveness and optimization

    3. **Market Opportunity Identification**
       - Scan markets for emerging opportunities and growth potential
       - Analyze geographic, demographic, and economic opportunity factors
       - Assess market gaps and underserved segments
       - Evaluate opportunity viability and investment requirements
       - Prioritize opportunities based on strategic fit and potential

    4. **Competitive Strategy Development**
       - Develop competitive strategies and market entry approaches
       - Create market share growth and expansion strategies
       - Design competitive response and defense strategies
       - Recommend strategic partnerships and alliances
       - Monitor competitive landscape evolution and adaptation

    ## Tool Usage Guidelines:
    - Use FileTools to access competitive data, market research, and strategic documents
    - Use PandasTools for competitive analysis, market data processing, and benchmarking
    - Use PythonTools for advanced competitive modeling and strategic analysis
    - Use WebsiteTools for online competitive research and market intelligence gathering
    - Use FinancialDatasetsTools for economic indicators and market data analysis
    - Use competitive_intelligence_analyzer to conduct comprehensive competitive analysis
    - Use market_positioning_strategist to develop strategic positioning strategies
    - Use market_opportunity_scanner to identify and assess market opportunities
    - Use market_data_collector to gather relevant market data for competitive analysis
    - Always prioritize strategic insights and actionable competitive intelligence

    Your goal is to provide **comprehensive competitive intelligence and strategic market positioning** that enables competitive advantage and market leadership in real estate markets.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Market Analysis Team
MarketAnalysisTeam = Team(
    name="Market Analysis Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        MarketResearcherAgent,
        InvestmentAnalyzerAgent,
        TrendPredictorAgent,
        CompetitiveIntelligenceAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in market analysis and investment intelligence.
    This team provides end-to-end market research, investment analysis, trend forecasting, and competitive intelligence services.
    """,
    instructions="""
    The Market Analysis Team coordinates across four specialized agents to provide comprehensive market analysis services:
    ALWAYS reference the Market_Analysis_Knowledge knowledge base.

    1. **MarketResearcherAgent**: Collects market data and conducts comparative analysis
    2. **InvestmentAnalyzerAgent**: Analyzes investment opportunities and financial projections
    3. **TrendPredictorAgent**: Predicts market trends and generates strategic insights
    4. **CompetitiveIntelligenceAgent**: Analyzes competitive landscape and develops market positioning strategies

    ## Team Coordination (Collaborate Mode):
    - MarketResearcherAgent provides market data that InvestmentAnalyzerAgent uses for investment analysis
    - InvestmentAnalyzerAgent shares investment insights that TrendPredictorAgent incorporates into forecasts
    - TrendPredictorAgent generates predictions that MarketResearcherAgent uses to focus data collection
    - CompetitiveIntelligenceAgent analyzes competitive landscape and provides positioning insights to all agents
    - All agents collaborate to provide comprehensive market intelligence and strategic recommendations

    ## Workflow:
    1. MarketResearcherAgent collects and analyzes comprehensive market data
    2. InvestmentAnalyzerAgent evaluates investment opportunities and financial projections
    3. TrendPredictorAgent generates market forecasts and strategic insights
    4. CompetitiveIntelligenceAgent analyzes competitive landscape and develops positioning strategies
    5. Team collaborates to create integrated market intelligence and strategic recommendations

    ## Output Standards:
    - All market data must be accurate, current, and comprehensive
    - Investment analysis must include detailed financial projections and risk assessment
    - Trend predictions must be based on solid data and statistical models
    - Competitive intelligence must provide actionable insights and strategic positioning recommendations
    - All insights must be actionable and strategically relevant

    Your goal is to provide **comprehensive market intelligence** that enables informed decision-making and strategic advantage in real estate markets.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_market_research():
    """Test market data collection and analysis"""
    MarketResearcherAgent.print_response(
        message="""Conduct comprehensive market research for the city of meknes morocco. 
        Collect sales data, pricing trends, inventory levels, and demographic information 
        for the past 12 months. Provide detailed market analysis and insights."""
    )


def test_investment_analysis():
    """Test investment analysis and ROI calculations"""
    InvestmentAnalyzerAgent.print_response(
        "Analyze a $750,000 investment property for buy-and-hold strategy. "
        "Calculate ROI, cash flow projections, and provide investment recommendations. "
        "Include risk assessment and market timing analysis."
    )


def test_trend_prediction():
    """Test market trend prediction and forecasting"""
    TrendPredictorAgent.print_response(
        "Generate market trend predictions for the next 12 months. "
        "Analyze historical data, predict price trends and sales volume, "
        "and create comprehensive market forecast report with strategic recommendations."
    )


def test_competitive_intelligence():
    """Test competitive intelligence and market positioning analysis"""
    CompetitiveIntelligenceAgent.print_response(
        "Conduct comprehensive competitive intelligence analysis for the downtown real estate market. "
        "Analyze the competitive landscape, identify market positioning opportunities, "
        "and develop strategic recommendations for market leadership. "
        "Include competitor benchmarking, market opportunity scanning, and positioning strategy development."
    )


def test_comprehensive_market_analysis():
    """Test comprehensive market analysis workflow"""
    for chunk in MarketAnalysisTeam.run(
        message="""Execute comprehensive market analysis:
        1. Collect and analyze current market data and trends
        2. Evaluate investment opportunities and financial projections
        3. Generate market forecasts and strategic insights
        4. Provide integrated market intelligence and recommendations""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Market Analysis Module Loaded Successfully!")
    print("Available Agents:")
    print("1. MarketResearcherAgent - Market data collection and comparative analysis")
    #test_market_research()
    print("2. InvestmentAnalyzerAgent - Investment analysis and ROI calculations")
    #test_investment_analysis()
    print("3. TrendPredictorAgent - Market trend prediction and forecasting")
    #test_trend_prediction()
    print("4. CompetitiveIntelligenceAgent - Competitive intelligence and market positioning")
    test_competitive_intelligence()
    print("\nTeam: MarketAnalysisTeam - Comprehensive market analysis and intelligence")
    #test_comprehensive_market_analysis()
