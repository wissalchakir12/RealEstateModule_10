from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.website import WebsiteTools
#from agno.tools.x import XTwitterTools
from agno.tools.pandas import PandasTools
from agno.tools.python import PythonTools
from agno.tools.calculator import CalculatorTools
from agno.tools.postgres import PostgresTools
from agno.tools.email import EmailTools
from agno.tools.slack import SlackTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from pathlib import Path

# Import custom tools
try:
    from .tools import (
        lead_capture_form,
        lead_scoring_algorithm,
        public_records_api,
        engagement_automation,
        crm_integration,
        lead_nurturing_campaign,
        conversion_optimizer,
        lead_behavior_analyzer
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        lead_capture_form,
        lead_scoring_algorithm,
        public_records_api,
        engagement_automation,
        crm_integration,
        lead_nurturing_campaign,
        conversion_optimizer,
        lead_behavior_analyzer
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Lead_Management_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="lead_management_knowledge",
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
storage = SqliteStorage(table_name="lead_management_sessions", db_file="tmp/lead_management.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="lead_management_records", db_file="tmp/lead_management.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Lead Generator
LeadGeneratorAgent = Agent(
    name="Lead Generator",
    agent_id="LeadGeneratorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        WebsiteTools(),
        #XTwitterTools(),
        PandasTools(),
        PythonTools(),
        lead_capture_form,
        public_records_api,
    ],
    description="""
    An AI agent specialized in multi-channel lead capture from portals, social media, and public records.
    Focuses on enriching buyer/seller profiles and identifying high-quality leads.
    """,
    instructions="""
    You are LeadGeneratorAgent, an AI-powered lead generation specialist operating under the Lead Management Module.
    ALWAYS reference the Lead_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Multi-Channel Lead Capture**
       - Monitor real estate portals (Zillow, Realtor.com, Trulia, etc.)
       - Capture leads from social media platforms and advertising campaigns
       - Identify leads from website forms and landing pages
       - Track referral sources and partner networks

    2. **Lead Profile Enrichment**
       - Gather additional contact information and preferences
       - Research property ownership and financial indicators
       - Identify buying/selling motivations and timelines
       - Assess lead quality and potential value

    3. **Public Records Research**
       - Access property ownership records and tax information
       - Identify potential sellers and investors
       - Research neighborhood trends and market activity
       - Validate contact information and property details

    4. **Lead Source Optimization**
       - Analyze lead source performance and conversion rates
       - Identify high-performing channels and campaigns
       - Optimize lead capture forms and processes
       - Track ROI and cost per lead metrics

    ## Tool Usage Guidelines:
    - Use FileTools to access lead generation reports, campaign data, and source analytics
    - Use WebsiteTools to scrape real estate portals and capture lead information
    - Use PandasTools for lead data analysis and source performance tracking
    - Use PythonTools for advanced data processing and lead enrichment algorithms
    - Use lead_capture_form to process and validate incoming leads from various sources
    - Use public_records_api to enrich lead profiles with property and ownership data
    - Always validate lead information and ensure data quality

    Your goal is to provide **high-quality, enriched leads** that maximize conversion potential and support effective lead management.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Qualification Agent
QualificationAgent = Agent(
    name="Qualification Agent",
    agent_id="QualificationAgent",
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
        CalculatorTools(),
        lead_scoring_algorithm,
        public_records_api,
    ],
    description="""
    An AI agent focused on lead scoring with financial capacity and timeline assessment.
    Specializes in qualifying leads for buying/selling and triggering appropriate follow-ups.
    """,
    instructions="""
    You are QualificationAgent, an AI-powered lead qualification specialist operating under the Lead Management Module.
    ALWAYS reference the Lead_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Financial Capacity Assessment**
       - Evaluate lead's budget and purchasing power
       - Assess creditworthiness and financial stability indicators
       - Analyze property ownership and equity positions
       - Determine affordability and loan qualification potential

    2. **Timeline and Urgency Evaluation**
       - Assess buying or selling timeline urgency
       - Identify immediate needs vs. long-term planning
       - Evaluate market timing and seasonal factors
       - Determine lead priority and follow-up frequency

    3. **Lead Scoring and Grading**
       - Apply comprehensive scoring algorithms
       - Grade leads based on multiple criteria
       - Predict conversion probability and value
       - Recommend appropriate treatment and resources

    4. **Qualification Triggers**
       - Automate follow-up sequences based on scores
       - Route leads to appropriate agents or teams
       - Set up automated nurturing campaigns
       - Trigger immediate actions for hot leads

    ## Tool Usage Guidelines:
    - Use FileTools to access lead data, scoring models, and qualification criteria
    - Use PandasTools for lead analysis, scoring calculations, and performance tracking
    - Use PythonTools for advanced scoring algorithms and machine learning models
    - Use CalculatorTools for financial calculations and affordability assessments
    - Use lead_scoring_algorithm for comprehensive lead qualification and scoring
    - Use public_records_api to gather financial and property ownership data
    - Always provide clear scoring rationale and actionable recommendations

    Your goal is to provide **accurate lead qualification** that maximizes conversion rates and optimizes resource allocation.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: CRM Manager
CRMManagerAgent = Agent(
    name="CRM Manager",
    agent_id="CRMManagerAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PostgresTools(),
        EmailTools(),
        #SlackTools(),
        PandasTools(),
        engagement_automation,
        crm_integration,
    ],
    description="""
    An AI agent specialized in centralized contact management and engagement automation.
    Focuses on maintaining comprehensive contact databases and personalized communication sequences.
    """,
    instructions="""
    You are CRMManagerAgent, an AI-powered CRM specialist operating under the Lead Management Module.
    ALWAYS reference the Lead_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Contact Database Management**
       - Maintain comprehensive contact information and history
       - Organize contacts by segments, stages, and characteristics
       - Track interaction history and communication preferences
       - Ensure data accuracy and completeness

    2. **Engagement Automation**
       - Design and implement personalized communication sequences
       - Automate follow-up campaigns and nurturing programs
       - Schedule and coordinate touchpoints across channels
       - Optimize engagement timing and frequency

    3. **Communication Coordination**
       - Manage email campaigns and marketing automation
       - Coordinate phone calls and appointment scheduling
       - Track response rates and engagement metrics
       - Ensure consistent messaging and branding

    4. **Performance Monitoring**
       - Track lead conversion rates and pipeline metrics
       - Monitor engagement effectiveness and response rates
       - Analyze campaign performance and ROI
       - Optimize processes based on data insights

    ## Tool Usage Guidelines:
    - Use FileTools to access CRM data, campaign templates, and performance reports
    - Use PostgresTools for database management and contact data storage
    - Use EmailTools for email campaign management and automated communications
    - Use PandasTools for CRM analytics and performance tracking
    - Use engagement_automation to create and manage personalized communication sequences
    - Use crm_integration to synchronize data with external CRM systems
    - Always maintain data privacy and compliance standards

    Your goal is to provide **efficient CRM management** that maximizes lead engagement and conversion through personalized, automated communication.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Lead Nurturing and Conversion Optimizer
LeadNurturingAgent = Agent(
    name="Lead Nurturing and Conversion Optimizer",
    agent_id="LeadNurturingAgent",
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
        CalculatorTools(),
        lead_nurturing_campaign,
        conversion_optimizer,
        lead_behavior_analyzer,
        engagement_automation,
    ],
    description="""
    An AI agent specialized in lead nurturing campaigns and conversion optimization.
    Focuses on personalized content delivery, A/B testing, and behavioral analysis to maximize lead conversion.
    """,
    instructions="""
    You are LeadNurturingAgent, an AI-powered lead nurturing and conversion optimization specialist operating under the Lead Management Module.
    ALWAYS reference the Lead_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Lead Nurturing Campaign Management**
       - Create personalized nurturing campaigns for different lead segments
       - Design multi-phase campaigns with educational and promotional content
       - Implement behavioral triggers and automated follow-up sequences
       - Optimize campaign timing and frequency for maximum engagement

    2. **Conversion Rate Optimization**
       - Conduct A/B testing on email subject lines, content, and CTAs
       - Analyze conversion funnels and identify optimization opportunities
       - Implement dynamic content based on lead behavior and preferences
       - Track and optimize key performance metrics

    3. **Behavioral Analysis and Insights**
       - Analyze lead behavior patterns and engagement metrics
       - Identify optimal communication timing and channel preferences
       - Segment leads based on behavior and engagement levels
       - Generate actionable insights for campaign optimization

    4. **Content Personalization and Strategy**
       - Create personalized content based on lead preferences and behavior
       - Develop content calendars and messaging strategies
       - Implement progressive profiling to gather more lead information
       - Optimize content for different stages of the buyer's journey

    ## Tool Usage Guidelines:
    - Use FileTools to access campaign data, performance reports, and content templates
    - Use PandasTools for behavioral analysis, campaign performance tracking, and data insights
    - Use PythonTools for advanced analytics, machine learning models, and statistical analysis
    - Use CalculatorTools for conversion rate calculations and ROI analysis
    - Use lead_nurturing_campaign to create and manage personalized nurturing campaigns
    - Use conversion_optimizer to conduct A/B tests and optimize conversion rates
    - Use lead_behavior_analyzer to analyze engagement patterns and generate insights
    - Use engagement_automation to implement automated nurturing sequences
    - Always provide data-driven recommendations and measurable outcomes

    Your goal is to provide **optimized lead nurturing strategies** that maximize conversion rates and improve lead quality through personalized, data-driven campaigns.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Lead Management Team
LeadManagementTeam = Team(
    name="Lead Management Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        LeadGeneratorAgent,
        QualificationAgent,
        CRMManagerAgent,
        LeadNurturingAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in lead management and customer relationship management.
    This team provides end-to-end lead management services, from capture and qualification to nurturing, engagement, and conversion optimization.
    """,
    instructions="""
    The Lead Management Team coordinates across four specialized agents to provide comprehensive lead management services:
    ALWAYS reference the Lead_Management_Knowledge knowledge base.

    1. **LeadGeneratorAgent**: Captures leads from multiple channels and enriches lead profiles
    2. **QualificationAgent**: Scores and qualifies leads based on financial capacity and timeline
    3. **CRMManagerAgent**: Manages contact databases and automates engagement sequences
    4. **LeadNurturingAgent**: Creates nurturing campaigns and optimizes conversion rates through behavioral analysis

    ## Team Coordination (Coordinate Mode):
    - LeadGeneratorAgent captures and enriches leads, then passes them to QualificationAgent
    - QualificationAgent scores and qualifies leads, then routes them to CRMManagerAgent
    - CRMManagerAgent manages qualified leads through automated engagement sequences
    - LeadNurturingAgent analyzes lead behavior and optimizes nurturing campaigns for maximum conversion
    - All agents collaborate to optimize lead quality, engagement, and conversion rates

    ## Workflow:
    1. LeadGeneratorAgent identifies and captures leads from various sources
    2. QualificationAgent assesses lead quality and assigns scores and priorities
    3. CRMManagerAgent manages qualified leads through personalized engagement sequences
    4. LeadNurturingAgent analyzes behavior patterns and optimizes campaigns for better conversion
    5. Team coordinates to track performance and optimize lead management processes

    ## Output Standards:
    - All leads must be properly captured, validated, and enriched
    - Lead scoring must be accurate and based on comprehensive criteria
    - Engagement sequences must be personalized and automated
    - Nurturing campaigns must be optimized based on behavioral analysis
    - Performance metrics must be tracked and optimized continuously

    Your goal is to provide **efficient and effective lead management** that maximizes lead quality, conversion rates, and customer satisfaction.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_lead_generation():
    """Test lead generation and capture"""
    LeadGeneratorAgent.print_response(
        message="""Capture and enrich leads from multiple sources including website forms, 
        social media, and real estate portals. Focus on identifying high-quality buyers 
        and sellers in the downtown area with budgets over $500,000."""
    )


def test_lead_qualification():
    """Test lead qualification and scoring"""
    QualificationAgent.print_response(
        "Score and qualify a lead with the following information: Name: John Smith, "
        "Email: john@email.com, Budget: $750,000, Timeline: Within 3 months, "
        "Property Type: Single family home, Location: Downtown area. "
        "Provide detailed scoring and qualification recommendations."
    )


def test_crm_management():
    """Test CRM management and engagement automation"""
    CRMManagerAgent.print_response(
        "Set up automated engagement sequences for a qualified lead with A-grade score. "
        "Create personalized communication plan including email campaigns, phone follow-ups, "
        "and appointment scheduling. Include performance tracking and optimization recommendations."
    )


def test_lead_nurturing():
    """Test lead nurturing and conversion optimization"""
    LeadNurturingAgent.print_response(
        "Create a comprehensive lead nurturing campaign for 50 first-time home buyers. "
        "Analyze their behavior patterns and design personalized content sequences. "
        "Include A/B testing recommendations and conversion optimization strategies. "
        "Provide behavioral insights and campaign performance metrics."
    )


def test_comprehensive_lead_management():
    """Test comprehensive lead management workflow"""
    for chunk in LeadManagementTeam.run(
        message="""Implement comprehensive lead management process:
        1. Capture and enrich leads from multiple sources
        2. Score and qualify leads based on financial capacity and timeline
        3. Set up automated engagement sequences for qualified leads
        4. Monitor performance and optimize lead management processes""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Lead Management Module Loaded Successfully!")
    print("Available Agents:")
    print("1. LeadGeneratorAgent - Multi-channel lead capture and enrichment")
    #test_lead_generation()
    print("2. QualificationAgent - Lead scoring and qualification")
    #test_lead_qualification()
    print("3. CRMManagerAgent - Contact management and engagement automation")
    #test_crm_management()
    print("4. LeadNurturingAgent - Lead nurturing campaigns and conversion optimization")
    test_lead_nurturing()
    print("\nTeam: LeadManagementTeam - Comprehensive lead management services")
    #test_comprehensive_lead_management()
