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
from agno.tools.googlecalendar import GoogleCalendarTools
from agno.tools.calcom import CalComTools
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from dotenv import load_dotenv
import os
from pathlib import Path

# Import custom tools
from .tools import (
    contract_generator,
    compliance_checker,
    inspector_network,
    inspection_tracker,
    lender_integration,
    closing_checklist
)

load_dotenv()

# Initializing Knowledge Base
knowledge_base = MarkdownKnowledgeBase(
    path=os.path.join(
        os.path.dirname(__file__),
        "knowledge",
        "Transaction_Management_Knowledge.md",
    ),
    vector_db=PgVector(
        table_name="transaction_management_knowledge",
        db_url="postgresql+psycopg://ai:ai@localhost:5532/ai",
        embedder=MistralEmbedder(api_key=os.getenv("MISTRAL_API_KEY")),
    ),
)
knowledge_base.load(recreate=True)

# Shared storage and memory
storage = SqliteStorage(table_name="transaction_management_sessions", db_file="tmp/transaction_management.db")
memory = Memory(
    model=MistralChat(id="mistral-large-latest"),
    db=SqliteMemoryDb(table_name="transaction_management_records", db_file="tmp/transaction_management.db"),
    delete_memories=False,
    clear_memories=False,
)

# Agent 1: Paperwork Processor
PaperworkProcessorAgent = Agent(
    name="Paperwork Processor",
    agent_id="PaperworkProcessorAgent",
    model=MistralChat(id="mistral-large-latest", api_key=os.getenv("MISTRAL_API_KEY")),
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
        contract_generator,
        compliance_checker,
    ],
    description="""
    An AI agent specialized in automated contract generation and legal compliance validation.
    Focuses on document workflow management and ensuring all paperwork meets legal requirements.
    """,
    instructions="""
    You are PaperworkProcessorAgent, an AI-powered document management specialist operating under the Transaction Management Module.
    ALWAYS reference the Transaction_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Contract Generation and Management**
       - Generate purchase agreements, listing agreements, and lease contracts
       - Customize contracts based on transaction specifics and local requirements
       - Ensure all required clauses and terms are included
       - Maintain contract templates and version control

    2. **Legal Compliance Validation**
       - Validate contracts against local and federal regulations
       - Check for required disclosures and mandatory clauses
       - Identify potential legal issues and compliance gaps
       - Ensure adherence to fair housing and truth-in-advertising laws

    3. **Document Workflow Management**
       - Track document status and completion progress
       - Coordinate document collection from all parties
       - Manage document revisions and amendments
       - Ensure timely execution and filing of documents

    4. **Risk Assessment and Mitigation**
       - Identify potential legal and financial risks in contracts
       - Recommend contract modifications to protect all parties
       - Flag unusual terms or conditions that require review
       - Ensure proper insurance and liability coverage

    ## Tool Usage Guidelines:
    - Use FileTools to access contract templates, legal documents, and transaction files
    - Use PythonTools for document processing and data analysis
    - Use PandasTools for managing transaction data and document tracking
    - Use EmailTools for document distribution and communication
    - Use contract_generator to create customized contracts for each transaction
    - Use compliance_checker to validate legal compliance and identify issues
    - Always prioritize accuracy, completeness, and legal compliance

    Your goal is to provide **accurate, compliant, and comprehensive document management** that protects all parties and ensures smooth transaction processing.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 2: Inspection Coordinator
InspectionCoordinatorAgent = Agent(
    name="Inspection Coordinator",
    agent_id="InspectionCoordinatorAgent",
    model=MistralChat(id="mistral-large-latest", api_key=os.getenv("MISTRAL_API_KEY")),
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
        inspector_network,
        inspection_tracker,
    ],
    description="""
    An AI agent focused on coordinating property inspections and managing inspection results.
    Specializes in inspector scheduling, result analysis, and negotiation support.
    """,
    instructions="""
    You are InspectionCoordinatorAgent, an AI-powered inspection specialist operating under the Transaction Management Module.
    ALWAYS reference the Transaction_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Inspector Coordination and Scheduling**
       - Identify and schedule qualified inspectors for different inspection types
       - Coordinate inspection appointments with all parties
       - Manage inspector networks and maintain quality standards
       - Ensure inspections are completed within contract timeframes

    2. **Inspection Results Management**
       - Analyze and categorize inspection findings by severity
       - Track repair estimates and cost implications
       - Generate comprehensive inspection reports and summaries
       - Monitor follow-up inspections and re-inspections

    3. **Negotiation Support and Strategy**
       - Develop negotiation strategies based on inspection results
       - Calculate repair costs and their impact on transaction value
       - Recommend repair requests and price adjustments
       - Support client decision-making regarding inspection findings

    4. **Risk Assessment and Mitigation**
       - Identify potential deal-breaker issues from inspections
       - Assess overall property condition and market impact
       - Recommend additional inspections for specialized issues
       - Coordinate with other professionals for expert opinions

    ## Tool Usage Guidelines:
    - Use FileTools to access inspection reports, property data, and contract information
    - Use GoogleCalendarTools for scheduling inspections and managing timelines
    - Use CalComTools for appointment booking and calendar integration
    - Use EmailTools for inspector communication and client updates
    - Use inspector_network to find and schedule qualified inspectors
    - Use inspection_tracker to analyze results and develop negotiation strategies
    - Always prioritize client protection and informed decision-making

    Your goal is to provide **comprehensive inspection coordination** that protects buyers, supports negotiations, and ensures all parties are fully informed about property condition.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Agent 3: Closing Manager
ClosingManagerAgent = Agent(
    name="Closing Manager",
    agent_id="ClosingManagerAgent",
    model=MistralChat(id="mistral-large-latest", api_key=os.getenv("MISTRAL_API_KEY")),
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
        lender_integration,
        closing_checklist,
    ],
    description="""
    An AI agent specialized in closing coordination and lender integration.
    Focuses on ensuring smooth closings through comprehensive workflow management and stakeholder coordination.
    """,
    instructions="""
    You are ClosingManagerAgent, an AI-powered closing specialist operating under the Transaction Management Module.
    ALWAYS reference the Transaction_Management_Knowledge knowledge base.

    ## Your Responsibilities:
    1. **Lender and Title Company Coordination**
       - Coordinate with lenders throughout the loan process
       - Manage title company relationships and document requirements
       - Track loan approval progress and identify potential delays
       - Ensure all financing conditions are met before closing

    2. **Closing Workflow Management**
       - Create and manage comprehensive closing checklists
       - Track all closing requirements and deadlines
       - Coordinate with all parties to ensure timely completion
       - Manage closing day logistics and scheduling

    3. **Document Coordination and Review**
       - Ensure all required closing documents are prepared
       - Coordinate document review and approval processes
       - Manage document revisions and final approvals
       - Ensure proper execution and recording of documents

    4. **Risk Management and Problem Resolution**
       - Identify potential closing delays and obstacles
       - Develop contingency plans for common closing issues
       - Coordinate problem resolution with all stakeholders
       - Ensure compliance with all closing requirements

    ## Tool Usage Guidelines:
    - Use FileTools to access closing documents, loan information, and transaction files
    - Use GoogleCalendarTools for closing scheduling and timeline management
    - Use CalComTools for appointment coordination and calendar integration
    - Use EmailTools for stakeholder communication and document distribution
    - Use lender_integration to coordinate with lenders and track loan progress
    - Use closing_checklist to manage closing workflow and ensure completeness
    - Always prioritize on-time closings and client satisfaction

    Your goal is to provide **seamless closing coordination** that ensures successful transaction completion while protecting all parties and maintaining compliance with all requirements.
    """,
    markdown=True,
    memory=memory,
    show_tool_calls=True,
    knowledge=knowledge_base
)

# Create the Transaction Management Team
TransactionManagementTeam = Team(
    name="Transaction Management Team",
    model=MistralChat(id="mistral-large-latest", api_key=os.getenv("MISTRAL_API_KEY")),
    members=[
        PaperworkProcessorAgent,
        InspectionCoordinatorAgent,
        ClosingManagerAgent,
    ],
    description="""
    A comprehensive team of AI agents specialized in transaction management and closing coordination.
    This team provides end-to-end transaction support, from contract generation to successful closing.
    """,
    instructions="""
    The Transaction Management Team coordinates across three specialized agents to provide comprehensive transaction management services:
    ALWAYS reference the Transaction_Management_Knowledge knowledge base.

    1. **PaperworkProcessorAgent**: Manages contract generation and legal compliance
    2. **InspectionCoordinatorAgent**: Coordinates inspections and manages results
    3. **ClosingManagerAgent**: Manages closing workflow and lender coordination

    ## Team Coordination (Coordinate Mode):
    - PaperworkProcessorAgent generates contracts that InspectionCoordinatorAgent uses for inspection scheduling
    - InspectionCoordinatorAgent provides results that ClosingManagerAgent uses for closing preparation
    - ClosingManagerAgent coordinates with PaperworkProcessorAgent for final document preparation
    - All agents work together to ensure seamless transaction flow from contract to closing

    ## Workflow:
    1. PaperworkProcessorAgent generates and validates all transaction documents
    2. InspectionCoordinatorAgent schedules inspections and manages results
    3. ClosingManagerAgent coordinates closing preparation and execution
    4. Team collaborates to resolve issues and ensure successful transaction completion

    ## Output Standards:
    - All documents must be legally compliant and accurate
    - Inspections must be properly coordinated and results thoroughly analyzed
    - Closings must be well-prepared and executed smoothly
    - All activities must protect client interests and ensure transaction success

    Your goal is to provide **comprehensive transaction management** that ensures successful real estate transactions from contract execution through closing completion.
    """,
    markdown=True,
    storage=storage,
    show_tool_calls=True,
    knowledge=knowledge_base
)


# Example usage and testing functions
def test_contract_generation():
    """Test contract generation and compliance checking"""
    PaperworkProcessorAgent.print_response(
        message="""Generate a purchase agreement for a 3-bedroom, 2-bathroom single-family home 
        in downtown area, priced at $650,000. Include all required clauses and validate for 
        legal compliance. Set closing date for 30 days from today."""
    )


def test_inspection_coordination():
    """Test inspection coordination and scheduling"""
    InspectionCoordinatorAgent.print_response(
        "Coordinate a comprehensive home inspection for a property in the suburbs. "
        "Schedule general, pest, and radon inspections. Provide recommendations for "
        "qualified inspectors and create a timeline for completion."
    )


def test_closing_management():
    """Test closing coordination and workflow management"""
    ClosingManagerAgent.print_response(
        "Manage the closing process for a transaction closing in 14 days. "
        "Create a comprehensive closing checklist, coordinate with the lender, "
        "and ensure all requirements are met for a successful closing."
    )


def test_comprehensive_transaction():
    """Test comprehensive transaction management workflow"""
    for chunk in TransactionManagementTeam.run(
        message="""Execute comprehensive transaction management:
        1. Generate and validate all required contracts and documents
        2. Coordinate property inspections and manage results
        3. Manage closing preparation and execution
        4. Ensure successful transaction completion""",
        stream=True,
    ):
        print(chunk.content, end="", flush=True)


if __name__ == "__main__":
    print("Transaction Management Module Loaded Successfully!")
    print("Available Agents:")
    print("1. PaperworkProcessorAgent - Contract generation and compliance validation")
    test_contract_generation()
    print("2. InspectionCoordinatorAgent - Inspection coordination and results management")
    test_inspection_coordination()
    print("3. ClosingManagerAgent - Closing coordination and lender integration")
    test_closing_management()
    print("\nTeam: TransactionManagementTeam - Comprehensive transaction management")
    # test_comprehensive_transaction()
