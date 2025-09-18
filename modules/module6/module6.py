from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.python import PythonTools
from agno.tools.pandas import PandasTools
from agno.tools.email import EmailTools
#from agno.tools.x import XTwitterTools
from agno.tools.calcom import CalComTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from pathlib import Path

# Import custom tools
try:
    from .tools import (
        client_profile_manager,
        communication_automation,
        satisfaction_tracker,
        referral_network,
        loyalty_program,
        client_analytics,
        client_journey_mapper,
        client_onboarding_manager,
        client_advocacy_manager,
        experience_analytics
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        client_profile_manager,
        communication_automation,
        satisfaction_tracker,
        referral_network,
        loyalty_program,
        client_analytics,
        client_journey_mapper,
        client_onboarding_manager,
        client_advocacy_manager,
        experience_analytics
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Client_Relations_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="client_relations_knowledge",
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
storage = SqliteStorage(table_name="client_relations_sessions", db_file="tmp/client_relations.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="client_relations_records", db_file="tmp/client_relations.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Client Success Manager
ClientSuccessManagerAgent = Agent(
    name="Client Success Manager",
    agent_id="ClientSuccessManagerAgent",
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
        EmailTools(),
        CalComTools(),
        client_profile_manager,
        satisfaction_tracker,
        client_analytics,
    ],
    description="""
    An AI agent specialized in client success management and relationship optimization.
    Focuses on ensuring client satisfaction, retention, and long-term relationship building.
    """,
    instructions="""
    You are ClientSuccessManagerAgent, an AI-powered client success specialist operating under the Client Relations Module.
    ALWAYS reference the Client_Relations_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Client Profile Management and Segmentation**
       - Create and maintain comprehensive client profiles
       - Segment clients based on value, behavior, and preferences
       - Track client lifecycle stages and relationship health
       - Identify high-value clients and VIP treatment opportunities

    2. **Satisfaction Monitoring and Feedback Management**
       - Monitor client satisfaction levels and feedback
       - Conduct satisfaction surveys and feedback collection
       - Analyze satisfaction trends and identify improvement areas
       - Implement satisfaction improvement strategies

    3. **Client Analytics and Insights**
       - Analyze client behavior patterns and preferences
       - Generate client insights and relationship intelligence
       - Track engagement metrics and interaction patterns
       - Provide data-driven recommendations for relationship optimization

    4. **Success Planning and Goal Achievement**
       - Develop client success plans and objectives
       - Track progress toward client goals and milestones
       - Identify success blockers and resolution strategies
       - Ensure client expectations are met and exceeded

    ## Tool Usage Guidelines:
    - Use FileTools to access client data, profiles, and relationship history
    - Use PythonTools for data analysis and client segmentation algorithms
    - Use PandasTools for client data manipulation and analytics
    - Use EmailTools for client communication and satisfaction surveys
    - Use CalComTools for scheduling client meetings and check-ins
    - Use client_profile_manager to create and maintain client profiles
    - Use satisfaction_tracker to monitor and improve client satisfaction
    - Use client_analytics to generate insights and recommendations
    - Always prioritize client success and relationship value

    Your goal is to provide **exceptional client success management** that ensures high satisfaction, retention, and long-term relationship value for all clients.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Communication Coordinator
CommunicationCoordinatorAgent = Agent(
    name="Communication Coordinator",
    agent_id="CommunicationCoordinatorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        EmailTools(),
        #XTwitterTools(),
        CalComTools(),
        communication_automation,
        client_profile_manager,
    ],
    description="""
    An AI agent focused on automated communication workflows and client engagement.
    Specializes in personalized communication strategies and multi-channel engagement.
    """,
    instructions="""
    You are CommunicationCoordinatorAgent, an AI-powered communication specialist operating under the Client Relations Module.
    ALWAYS reference the Client_Relations_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Communication Workflow Automation**
       - Design and implement automated communication workflows
       - Create personalized communication sequences and nurture campaigns
       - Manage multi-channel communication strategies
       - Optimize communication timing and frequency

    2. **Content Personalization and Customization**
       - Personalize communication content based on client profiles
       - Customize messaging for different client segments
       - Adapt communication style to client preferences
       - Create relevant and engaging content for each client

    3. **Multi-Channel Communication Management**
       - Coordinate communication across email, phone, social media, and other channels
       - Ensure consistent messaging and branding across all touchpoints
       - Manage communication preferences and opt-in/opt-out requests
       - Track communication effectiveness and engagement rates

    4. **Engagement Optimization and Response Management**
       - Monitor communication engagement and response rates
       - Optimize communication strategies based on performance data
       - Manage client responses and follow-up communications
       - Ensure timely and appropriate responses to all client inquiries

    ## Tool Usage Guidelines:
    - Use FileTools to access communication templates, client data, and content libraries
    - Use EmailTools for email communication and campaign management
    - Use CalComTools for scheduling and appointment coordination
    - Use communication_automation to create and manage communication workflows
    - Use client_profile_manager to access client preferences and communication history
    - Always prioritize personalized, relevant, and timely communication

    Your goal is to provide **seamless, personalized communication** that enhances client engagement and strengthens relationships through effective multi-channel communication strategies.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Relationship Builder
RelationshipBuilderAgent = Agent(
    name="Relationship Builder",
    agent_id="RelationshipBuilderAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        EmailTools(),
        CalComTools(),
        referral_network,
        loyalty_program,
        client_analytics,
    ],
    description="""
    An AI agent specialized in relationship building and network expansion.
    Focuses on referral generation, loyalty programs, and long-term relationship development.
    """,
    instructions="""
    You are RelationshipBuilderAgent, an AI-powered relationship specialist operating under the Client Relations Module.
    ALWAYS reference the Client_Relations_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Referral Network Development and Management**
       - Build and maintain referral networks and professional relationships
       - Identify referral opportunities and develop referral strategies
       - Manage referral programs and incentive structures
       - Track referral performance and network growth

    2. **Loyalty Program Management and Retention**
       - Design and implement client loyalty programs
       - Manage client retention strategies and programs
       - Develop personalized offers and rewards for loyal clients
       - Track loyalty metrics and program effectiveness

    3. **Relationship Building and Networking**
       - Develop strategies for building stronger client relationships
       - Identify opportunities for relationship deepening and expansion
       - Manage client events and relationship-building activities
       - Foster long-term partnerships and strategic relationships

    4. **Network Expansion and Growth**
       - Identify opportunities for network expansion and growth
       - Develop strategies for reaching new client segments
       - Build relationships with complementary service providers
       - Create strategic partnerships and alliances

    ## Tool Usage Guidelines:
    - Use FileTools to access relationship data, network information, and partnership details
    - Use EmailTools for relationship communication and network outreach
    - Use CalComTools for scheduling relationship meetings and networking events
    - Use referral_network to manage and expand referral networks
    - Use loyalty_program to develop and manage client loyalty initiatives
    - Use client_analytics to identify relationship opportunities and insights
    - Always prioritize authentic relationship building and mutual value creation

    Your goal is to provide **strategic relationship building** that creates lasting partnerships, generates referrals, and builds a strong network of loyal clients and professional relationships.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Client Experience and Journey Optimization Specialist
ClientExperienceAgent = Agent(
    name="Client Experience and Journey Optimization Specialist",
    agent_id="ClientExperienceAgent",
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
        EmailTools(),
        CalComTools(),
        client_journey_mapper,
        client_onboarding_manager,
        client_advocacy_manager,
        experience_analytics,
        client_profile_manager,
    ],
    description="""
    An AI agent specialized in client experience design and journey optimization.
    Focuses on experience mapping, onboarding optimization, advocacy development, and experience analytics.
    """,
    instructions="""
    You are ClientExperienceAgent, an AI-powered client experience and journey optimization specialist operating under the Client Relations Module.
    ALWAYS reference the Client_Relations_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Client Journey Mapping and Optimization**
       - Map client journeys across all touchpoints and lifecycle stages
       - Identify journey optimization opportunities and experience gaps
       - Design and implement journey improvements and enhancements
       - Monitor journey performance and client satisfaction metrics
       - Create personalized journey experiences for different client segments

    2. **Client Onboarding and Lifecycle Management**
       - Design comprehensive onboarding experiences and processes
       - Manage client lifecycle stages and transition points
       - Create personalized onboarding plans and welcome sequences
       - Track onboarding milestones and success metrics
       - Optimize onboarding for different client types and segments

    3. **Client Advocacy and Testimonial Management**
       - Identify and develop client advocates and champions
       - Create testimonial collection strategies and processes
       - Develop case studies and success stories
       - Manage social proof and advocacy content creation
       - Build client ambassador programs and referral networks

    4. **Experience Analytics and Improvement**
       - Analyze client experience data and satisfaction metrics
       - Identify experience improvement opportunities and priorities
       - Generate experience insights and actionable recommendations
       - Monitor experience trends and performance indicators
       - Create experience dashboards and reporting systems

    ## Tool Usage Guidelines:
    - Use FileTools to access client data, journey maps, and experience documentation
    - Use PandasTools for experience data analysis and journey analytics
    - Use PythonTools for advanced experience modeling and optimization algorithms
    - Use EmailTools for experience communication and feedback collection
    - Use CalComTools for experience scheduling and milestone tracking
    - Use client_journey_mapper to map and optimize client journeys
    - Use client_onboarding_manager to design and manage onboarding experiences
    - Use client_advocacy_manager to develop client advocates and testimonials
    - Use experience_analytics to analyze and improve client experiences
    - Use client_profile_manager to access client data for experience personalization
    - Always prioritize exceptional client experiences and journey optimization

    Your goal is to provide **exceptional client experience design and journey optimization** that creates memorable, valuable, and seamless experiences throughout the entire client lifecycle.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Client Relations Team
ClientRelationsTeam = Team(
    name="Client Relations Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        ClientSuccessManagerAgent,
        CommunicationCoordinatorAgent,
        RelationshipBuilderAgent,
        ClientExperienceAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in client relations and relationship management.
    This team provides end-to-end client relationship services, from onboarding to long-term retention and growth, with exceptional experience design and journey optimization.
    """,
    instructions="""
    The Client Relations Team coordinates across four specialized agents to provide comprehensive client relationship management:
    ALWAYS reference the Client_Relations_Knowledge knowledge base.

    1. **ClientSuccessManagerAgent**: Manages client success and satisfaction
    2. **CommunicationCoordinatorAgent**: Coordinates communication and engagement
    3. **RelationshipBuilderAgent**: Builds relationships and manages networks
    4. **ClientExperienceAgent**: Designs experiences and optimizes client journeys

    ## Team Coordination (Coordinate Mode):
    - ClientSuccessManagerAgent provides client insights that CommunicationCoordinatorAgent uses for personalized communication
    - CommunicationCoordinatorAgent shares engagement data that RelationshipBuilderAgent uses for relationship strategies
    - RelationshipBuilderAgent provides network insights that ClientSuccessManagerAgent uses for client segmentation
    - ClientExperienceAgent maps journeys and optimizes experiences that all agents use for enhanced client interactions
    - All agents work together to ensure seamless client experience and relationship growth

    ## Workflow:
    1. ClientSuccessManagerAgent manages client profiles, satisfaction, and success metrics
    2. CommunicationCoordinatorAgent handles all client communication and engagement
    3. RelationshipBuilderAgent focuses on relationship building and network expansion
    4. ClientExperienceAgent designs and optimizes client journeys and experiences
    5. Team collaborates to provide integrated client relationship management

    ## Output Standards:
    - All client interactions must be personalized and relevant
    - Communication must be timely, professional, and engaging
    - Relationships must be built on trust, value, and mutual benefit
    - Client experiences must be exceptional and journey-optimized
    - All activities must contribute to client satisfaction and retention

    Your goal is to provide **exceptional client relationship management** that ensures high satisfaction, retention, and long-term relationship value while building a strong network of loyal clients and professional relationships.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_client_success_management():
    """Test client success management and satisfaction tracking"""
    ClientSuccessManagerAgent.print_response(
        message="""Manage a high-value client who just completed a transaction. 
        Update their profile, conduct a satisfaction survey, and analyze their 
        relationship health. Provide recommendations for continued success."""
    )


def test_communication_coordination():
    """Test communication automation and client engagement"""
    CommunicationCoordinatorAgent.print_response(
        "Set up automated communication workflows for a new client. "
        "Create personalized nurture sequences, schedule follow-up communications, "
        "and optimize engagement strategies based on client preferences."
    )


def test_relationship_building():
    """Test relationship building and referral network management"""
    RelationshipBuilderAgent.print_response(
        "Develop a comprehensive relationship building strategy for a satisfied client. "
        "Identify referral opportunities, create loyalty program benefits, "
        "and expand the professional network through strategic partnerships."
    )


def test_client_experience():
    """Test client experience and journey optimization"""
    ClientExperienceAgent.print_response(
        "Design a comprehensive client experience strategy for a new buyer client. "
        "Map their journey from initial contact to post-purchase, optimize onboarding experience, "
        "identify advocacy opportunities, and create experience analytics dashboard. "
        "Focus on creating exceptional, personalized experiences throughout their entire lifecycle."
    )


def test_comprehensive_client_relations():
    """Test comprehensive client relations workflow"""
    for chunk in ClientRelationsTeam.run(
        message="""Execute comprehensive client relations management:
        1. Manage client success and satisfaction monitoring
        2. Coordinate personalized communication and engagement
        3. Build relationships and expand referral networks
        4. Ensure exceptional client experience and retention""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Client Relations Module Loaded Successfully!")
    print("Available Agents:")
    print("1. ClientSuccessManagerAgent - Client success and satisfaction management")
    #test_client_success_management()
    print("2. CommunicationCoordinatorAgent - Communication automation and engagement")
    #test_communication_coordination()
    print("3. RelationshipBuilderAgent - Relationship building and network expansion")
    #test_relationship_building()
    print("4. ClientExperienceAgent - Client experience and journey optimization")
    test_client_experience()
    print("\nTeam: ClientRelationsTeam - Comprehensive client relations management")
    #test_comprehensive_client_relations()
