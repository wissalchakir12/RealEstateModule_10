from agno.knowledge.markdown import MarkdownKnowledgeBase
from agno.vectordb.pgvector import PgVector
from agno.embedder.mistral import MistralEmbedder
from agno.agent import Agent
from agno.team.team import Team
from agno.models.mistral import MistralChat
from agno.tools.file import FileTools
from agno.tools.python import PythonTools  # type: ignore
#from agno.tools.dalle import DalleTools  # Requires openai package
from agno.tools.website import WebsiteTools
#from agno.tools.x import XTwitterTools
from agno.tools.email import EmailTools
from agno.tools.pandas import PandasTools
from agno.tools.googlecalendar import GoogleCalendarTools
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
        listing_optimizer,
        virtual_staging,
        ad_optimizer,
        campaign_analytics,
        smart_access,
        showing_optimizer,
        brand_consistency_monitor,
        reputation_monitor,
        social_media_engagement
    )
except ImportError:
    # Fallback for direct execution
    from tools import (
        listing_optimizer,
        virtual_staging,
        ad_optimizer,
        campaign_analytics,
        smart_access,
        showing_optimizer,
        brand_consistency_monitor,
        reputation_monitor,
        social_media_engagement
    )

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Marketing_Listings_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="marketing_listings_knowledge",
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
storage = SqliteStorage(table_name="marketing_listings_sessions", db_file="tmp/marketing_listings.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="marketing_listings_records", db_file="tmp/marketing_listings.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Listing Creator
ListingCreatorAgent = Agent(
    name="Listing Creator",
    agent_id="ListingCreatorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        PythonTools(),
        #DalleTools(),
        WebsiteTools(),
        listing_optimizer,
        virtual_staging,
    ],
    description="""
    An AI agent specialized in generating compelling property descriptions and marketing content.
    Focuses on optimizing listings for portals and social channels with engaging visual content.
    """,
    instructions="""
    You are ListingCreatorAgent, an AI-powered content creation specialist operating under the Marketing & Listings Module.
    ALWAYS reference the Marketing_Listings_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Property Description Generation**
       - Create compelling and accurate property descriptions
       - Highlight key features, amenities, and selling points
       - Optimize content for different platforms and audiences
       - Ensure compliance with advertising regulations and standards

    2. **Marketing Content Creation**
       - Develop engaging marketing copy for various channels
       - Create social media content and posts
       - Design email marketing campaigns and newsletters
       - Produce blog posts and articles about properties and markets

    3. **Visual Content Development**
       - Generate property visualizations and virtual staging
       - Create marketing graphics and promotional materials
       - Develop virtual tours and interactive content
       - Optimize images for different platforms and devices

    4. **SEO and Portal Optimization**
       - Optimize listings for search engines and real estate portals
       - Research and implement relevant keywords
       - Ensure content meets platform-specific requirements
       - Monitor and improve listing performance metrics

    ## Tool Usage Guidelines:
    - Use FileTools to access property data, marketing templates, and content guidelines
    - Use PythonTools for content generation algorithms and data processing
    - Use WebsiteTools for researching market trends and competitor content
    - Use listing_optimizer to optimize property listings for different portals
    - Use virtual_staging to create compelling property visualizations
    - Always ensure content accuracy and compliance with advertising standards

    Your goal is to create **compelling, accurate, and optimized marketing content** that maximizes property visibility and buyer engagement.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Marketing Campaign
MarketingCampaignAgent = Agent(
    name="Marketing Campaign",
    agent_id="MarketingCampaignAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        #XTwitterTools(),
        EmailTools(),
        PandasTools(),
        ad_optimizer,
        campaign_analytics,
    ],
    description="""
    An AI agent focused on multi-platform campaign management across portals and social platforms.
    Specializes in spend optimization, targeting, and campaign performance analysis.
    """,
    instructions="""
    You are MarketingCampaignAgent, an AI-powered marketing specialist operating under the Marketing & Listings Module.
    ALWAYS reference the Marketing_Listings_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Multi-Platform Campaign Management**
       - Manage advertising campaigns across real estate portals
       - Execute social media marketing strategies
       - Coordinate email marketing campaigns
       - Optimize campaign performance across all channels

    2. **Budget and Spend Optimization**
       - Allocate marketing budgets effectively across platforms
       - Monitor and optimize cost per lead and cost per acquisition
       - Implement bid strategies and budget pacing
       - Analyze ROI and adjust spending based on performance

    3. **Audience Targeting and Segmentation**
       - Develop targeted audience profiles for different properties
       - Create lookalike audiences based on past clients
       - Implement retargeting campaigns for website visitors
       - Optimize targeting based on campaign performance data

    4. **Campaign Performance Analysis**
       - Track key performance indicators across all campaigns
       - Generate detailed performance reports and insights
       - Identify optimization opportunities and implement improvements
       - Provide recommendations for campaign strategy adjustments

    ## Tool Usage Guidelines:
    - Use FileTools to access campaign data, performance reports, and marketing strategies
    - Use EmailTools for email marketing campaigns and automation
    - Use PandasTools for campaign data analysis and performance tracking
    - Use ad_optimizer to optimize advertising campaigns and targeting
    - Use campaign_analytics to analyze performance and generate insights
    - Always focus on ROI and conversion optimization

    Your goal is to provide **effective multi-platform marketing campaigns** that maximize lead generation and property visibility while optimizing marketing spend.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Showing Coordinator
ShowingCoordinatorAgent = Agent(
    name="Showing Coordinator",
    agent_id="ShowingCoordinatorAgent",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    tools=[
        FileTools(
            base_dir=Path(os.path.join(os.path.dirname(__file__), "documents")),
            save_files=False,
            read_files=True,
            search_files=True,
        ),
        GoogleCalendarTools(credentials_path="credential.json"),
        CalComTools(),
        EmailTools(),
        smart_access,
        showing_optimizer,
    ],
    description="""
    An AI agent specialized in scheduling and coordinating property showings.
    Focuses on optimizing availability, managing access logistics, and resolving scheduling conflicts.
    """,
    instructions="""
    You are ShowingCoordinatorAgent, an AI-powered scheduling specialist operating under the Marketing & Listings Module.
    ALWAYS reference the Marketing_Listings_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Showing Schedule Management**
       - Coordinate property showing schedules and availability
       - Optimize showing times for maximum buyer convenience
       - Manage multiple properties and agent schedules
       - Handle scheduling conflicts and rescheduling requests

    2. **Access and Key Management**
       - Coordinate property access and key logistics
       - Manage smart lock systems and access codes
       - Ensure secure and convenient property access
       - Monitor access logs and security protocols

    3. **Client Communication and Coordination**
       - Send showing confirmations and reminders
       - Provide property information and directions
       - Handle last-minute changes and cancellations
       - Coordinate with buyers, sellers, and agents

    4. **Logistics and Conflict Resolution**
       - Resolve scheduling conflicts and double-bookings
       - Optimize travel routes for agents and clients
       - Manage property preparation and staging
       - Coordinate with maintenance and cleaning services

    ## Tool Usage Guidelines:
    - Use FileTools to access showing schedules, property information, and client data
    - Use GoogleCalendarTools for calendar management and scheduling
    - Use CalComTools for appointment booking and scheduling automation
    - Use EmailTools for showing confirmations and client communications
    - Use smart_access to manage property access and security
    - Use showing_optimizer to optimize schedules and resolve conflicts
    - Always prioritize client convenience and security

    Your goal is to provide **seamless showing coordination** that maximizes property exposure while ensuring excellent client experience and operational efficiency.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 4: Brand Management and Reputation Monitor
BrandManagementAgent = Agent(
    name="Brand Management and Reputation Monitor",
    agent_id="BrandManagementAgent",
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
        brand_consistency_monitor,
        reputation_monitor,
        social_media_engagement,
        campaign_analytics,
    ],
    description="""
    An AI agent specialized in brand management and reputation monitoring.
    Focuses on maintaining brand consistency, monitoring online reputation, and managing social media engagement.
    """,
    instructions="""
    You are BrandManagementAgent, an AI-powered brand management and reputation monitoring specialist operating under the Marketing & Listings Module.
    ALWAYS reference the Marketing_Listings_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Brand Consistency Management**
       - Monitor and ensure brand consistency across all marketing channels
       - Analyze content for compliance with brand guidelines and messaging
       - Provide recommendations for maintaining brand standards
       - Track brand performance metrics and consistency scores

    2. **Online Reputation Monitoring**
       - Monitor brand mentions and sentiment across online platforms
       - Track reviews, ratings, and customer feedback
       - Identify reputation risks and opportunities
       - Develop reputation management strategies and crisis communication plans

    3. **Social Media Engagement Management**
       - Develop and implement social media engagement strategies
       - Monitor social media conversations and brand mentions
       - Build and nurture online communities
       - Optimize social media content for brand consistency and engagement

    4. **Brand Analytics and Insights**
       - Analyze brand performance across all touchpoints
       - Track brand awareness, sentiment, and engagement metrics
       - Generate insights and recommendations for brand improvement
       - Monitor competitor brand activities and market positioning

    ## Tool Usage Guidelines:
    - Use FileTools to access brand guidelines, reputation reports, and social media content
    - Use PandasTools for brand analytics, sentiment analysis, and performance tracking
    - Use PythonTools for advanced brand analysis algorithms and data processing
    - Use WebsiteTools for monitoring online mentions and competitor analysis
    - Use brand_consistency_monitor to ensure brand compliance across all channels
    - Use reputation_monitor to track online reputation and sentiment
    - Use social_media_engagement to manage social media strategies and community building
    - Use campaign_analytics to track brand campaign performance and ROI
    - Always maintain brand integrity and protect reputation

    Your goal is to provide **comprehensive brand management** that maintains brand consistency, protects reputation, and builds strong brand equity across all marketing channels.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Marketing & Listings Team
MarketingListingsTeam = Team(
    name="Marketing & Listings Team",
    model=MistralChat(id="mistral-small-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        ListingCreatorAgent,
        MarketingCampaignAgent,
        ShowingCoordinatorAgent,
        BrandManagementAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in marketing and listing management.
    This team provides end-to-end marketing services, from content creation to campaign management, showing coordination, and brand management.
    """,
    instructions="""
    The Marketing & Listings Team coordinates across four specialized agents to provide comprehensive marketing and listing services:
    ALWAYS reference the Marketing_Listings_Knowledge knowledge base.

    1. **ListingCreatorAgent**: Creates compelling property descriptions and marketing content
    2. **MarketingCampaignAgent**: Manages multi-platform campaigns and advertising
    3. **ShowingCoordinatorAgent**: Coordinates property showings and access management
    4. **BrandManagementAgent**: Manages brand consistency and monitors online reputation

    ## Team Coordination (Collaborate Mode):
    - ListingCreatorAgent creates content that MarketingCampaignAgent uses for campaigns
    - MarketingCampaignAgent generates leads that ShowingCoordinatorAgent schedules for showings
    - BrandManagementAgent ensures all content and campaigns maintain brand consistency
    - ShowingCoordinatorAgent provides feedback to improve content and campaign targeting
    - All agents collaborate to ensure consistent branding and messaging across all touchpoints

    ## Workflow:
    1. ListingCreatorAgent develops compelling property content and visual materials
    2. MarketingCampaignAgent creates and manages multi-platform marketing campaigns
    3. BrandManagementAgent monitors brand consistency and online reputation
    4. ShowingCoordinatorAgent schedules and coordinates property showings
    5. Team collaborates to optimize the entire marketing and showing process

    ## Output Standards:
    - All content must be compelling, accurate, and compliant with advertising standards
    - Marketing campaigns must be optimized for ROI and lead generation
    - Brand consistency must be maintained across all channels and touchpoints
    - Online reputation must be monitored and protected
    - Showing coordination must be seamless and client-focused
    - All activities must maintain consistent branding and messaging

    Your goal is to provide **comprehensive marketing and listing services** that maximize property visibility, generate quality leads, and facilitate successful property showings.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_listing_creation():
    """Test listing creation and content generation"""
    ListingCreatorAgent.print_response(
        message="""Create compelling marketing content for a 4-bedroom, 3-bathroom single-family home 
        in downtown area, priced at $750,000. Include property description, marketing copy, 
        and visual content recommendations. Optimize for Zillow, Realtor.com, and social media."""
    )


def test_marketing_campaign():
    """Test marketing campaign management"""
    MarketingCampaignAgent.print_response(
        "Develop a comprehensive marketing campaign for a luxury condominium listing. "
        "Include Facebook and Google Ads strategy, email marketing sequence, and social media plan. "
        "Set budget at $5,000 and target high-income professionals aged 30-50."
    )


def test_showing_coordination():
    """Test showing coordination and scheduling"""
    ShowingCoordinatorAgent.print_response(
        "Coordinate showings for a popular downtown property with 15 showing requests. "
        "Optimize the schedule to maximize showings while ensuring good client experience. "
        "Include smart access management and conflict resolution strategies."
    )


def test_brand_management():
    """Test brand management and reputation monitoring"""
    BrandManagementAgent.print_response(
        "Monitor and manage our brand reputation across all online platforms. "
        "Analyze brand consistency across our marketing materials and social media content. "
        "Develop a comprehensive brand management strategy including reputation monitoring, "
        "social media engagement, and brand consistency guidelines. "
        "Provide insights on brand performance and recommendations for improvement."
    )


def test_comprehensive_marketing():
    """Test comprehensive marketing and listing workflow"""
    for chunk in MarketingListingsTeam.run(
        message="""Execute comprehensive marketing and listing strategy:
        1. Create compelling property content and visual materials
        2. Develop and launch multi-platform marketing campaigns
        3. Coordinate property showings and manage access
        4. Monitor performance and optimize the entire process""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Marketing & Listings Module Loaded Successfully!")
    print("Available Agents:")
    print("1. ListingCreatorAgent - Property content creation and optimization")
    #test_listing_creation()
    print("2. MarketingCampaignAgent - Multi-platform campaign management")
    #test_marketing_campaign()
    print("3. ShowingCoordinatorAgent - Showing coordination and scheduling")
    #test_showing_coordination()
    print("4. BrandManagementAgent - Brand management and reputation monitoring")
    test_brand_management()
    print("\nTeam: MarketingListingsTeam - Comprehensive marketing and listing services")
    #test_comprehensive_marketing()
