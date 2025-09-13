from agno.tools import tool
from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import re


@tool(
    name="contract_generator",
    description="Automated contract generation and document workflow management",
    show_result=True,
)
def contract_generator(
    transaction_data: Dict[str, Any],
    contract_type: str = "purchase_agreement",
    template_version: str = "standard",
    customization_options: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Automated contract generation and document workflow management.
    
    Args:
        transaction_data: Transaction information and parties involved
        contract_type: Type of contract (purchase_agreement, listing_agreement, lease)
        template_version: Contract template version to use
        customization_options: Additional customization options
        
    Returns:
        Dictionary containing generated contract and workflow information
    """
    # Contract templates
    contract_templates = {
        "purchase_agreement": {
            "name": "Residential Purchase Agreement",
            "sections": [
                "property_description",
                "purchase_price",
                "financing_terms",
                "closing_date",
                "contingencies",
                "inspection_period",
                "appraisal_contingency",
                "title_insurance",
                "possession_date",
                "signatures"
            ],
            "required_fields": [
                "buyer_name", "seller_name", "property_address", 
                "purchase_price", "closing_date", "earnest_money"
            ]
        },
        "listing_agreement": {
            "name": "Exclusive Right to Sell Listing Agreement",
            "sections": [
                "property_description",
                "listing_price",
                "commission_terms",
                "listing_period",
                "marketing_terms",
                "showing_procedures",
                "termination_clauses",
                "signatures"
            ],
            "required_fields": [
                "seller_name", "property_address", "listing_price",
                "commission_rate", "listing_period"
            ]
        },
        "lease_agreement": {
            "name": "Residential Lease Agreement",
            "sections": [
                "property_description",
                "rental_amount",
                "lease_term",
                "security_deposit",
                "utilities_responsibility",
                "maintenance_terms",
                "pet_policy",
                "termination_clauses",
                "signatures"
            ],
            "required_fields": [
                "tenant_name", "landlord_name", "property_address",
                "rental_amount", "lease_term", "security_deposit"
            ]
        }
    }
    
    template = contract_templates.get(contract_type, contract_templates["purchase_agreement"])
    
    # Validate required fields
    missing_fields = []
    for field in template["required_fields"]:
        if field not in transaction_data:
            missing_fields.append(field)
    
    if missing_fields:
        return {
            "error": "Missing required fields",
            "missing_fields": missing_fields,
            "required_fields": template["required_fields"]
        }
    
    # Generate contract content
    contract_content = {
        "contract_id": f"CONTRACT_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "contract_type": contract_type,
        "template_version": template_version,
        "generation_date": datetime.now().isoformat(),
        "parties": {
            "buyer": transaction_data.get("buyer_name", ""),
            "seller": transaction_data.get("seller_name", ""),
            "agent": transaction_data.get("agent_name", ""),
            "broker": transaction_data.get("broker_name", "")
        },
        "property_details": {
            "address": transaction_data.get("property_address", ""),
            "legal_description": transaction_data.get("legal_description", ""),
            "property_type": transaction_data.get("property_type", "residential"),
            "lot_size": transaction_data.get("lot_size", ""),
            "year_built": transaction_data.get("year_built", "")
        },
        "financial_terms": {
            "purchase_price": transaction_data.get("purchase_price", 0),
            "earnest_money": transaction_data.get("earnest_money", 0),
            "down_payment": transaction_data.get("down_payment", 0),
            "financing_type": transaction_data.get("financing_type", "conventional"),
            "interest_rate": transaction_data.get("interest_rate", 0)
        },
        "timeline": {
            "contract_date": datetime.now().isoformat(),
            "closing_date": transaction_data.get("closing_date", ""),
            "inspection_period": transaction_data.get("inspection_period", "10 days"),
            "appraisal_deadline": transaction_data.get("appraisal_deadline", "21 days"),
            "loan_approval_deadline": transaction_data.get("loan_approval_deadline", "30 days")
        },
        "contingencies": {
            "inspection_contingency": transaction_data.get("inspection_contingency", True),
            "appraisal_contingency": transaction_data.get("appraisal_contingency", True),
            "financing_contingency": transaction_data.get("financing_contingency", True),
            "sale_of_buyer_home": transaction_data.get("sale_of_buyer_home", False)
        }
    }
    
    # Generate workflow steps
    workflow_steps = [
        {
            "step": 1,
            "action": "Contract Generation",
            "status": "completed",
            "timestamp": datetime.now().isoformat(),
            "responsible_party": "system"
        },
        {
            "step": 2,
            "action": "Contract Review",
            "status": "pending",
            "estimated_completion": (datetime.now() + timedelta(hours=24)).isoformat(),
            "responsible_party": "agent"
        },
        {
            "step": 3,
            "action": "Client Signatures",
            "status": "pending",
            "estimated_completion": (datetime.now() + timedelta(days=3)).isoformat(),
            "responsible_party": "clients"
        },
        {
            "step": 4,
            "action": "Contract Execution",
            "status": "pending",
            "estimated_completion": (datetime.now() + timedelta(days=5)).isoformat(),
            "responsible_party": "system"
        }
    ]
    
    return {
        "contract_generation": {
            "success": True,
            "contract_id": contract_content["contract_id"],
            "contract_type": contract_type,
            "template_used": template["name"]
        },
        "contract_content": contract_content,
        "workflow_steps": workflow_steps,
        "validation": {
            "required_fields_complete": len(missing_fields) == 0,
            "missing_fields": missing_fields,
            "validation_score": round((len(template["required_fields"]) - len(missing_fields)) / len(template["required_fields"]) * 100, 1)
        },
        "next_steps": {
            "immediate": "Review generated contract for accuracy",
            "follow_up": "Schedule client meeting for contract review",
            "deadline": "Complete contract execution within 5 days"
        },
        "created_date": datetime.now().isoformat()
    }


@tool(
    name="compliance_checker",
    description="Legal compliance validation and discrepancy flagging",
    show_result=True,
)
def compliance_checker(
    document_data: Dict[str, Any],
    document_type: str = "purchase_agreement",
    jurisdiction: str = "state",
    compliance_level: str = "standard",
) -> Dict[str, Any]:
    """
    Legal compliance validation and discrepancy flagging.
    
    Args:
        document_data: Document content and terms to validate
        document_type: Type of document being validated
        jurisdiction: Legal jurisdiction for compliance rules
        compliance_level: Level of compliance checking (basic, standard, comprehensive)
        
    Returns:
        Dictionary containing compliance validation results and recommendations
    """
    # Compliance rules by document type
    compliance_rules = {
        "purchase_agreement": {
            "required_clauses": [
                "property_description",
                "purchase_price",
                "closing_date",
                "earnest_money",
                "inspection_rights",
                "title_insurance",
                "default_remedies"
            ],
            "financial_limits": {
                "max_earnest_money_percent": 0.05,  # 5% of purchase price
                "min_earnest_money": 1000,
                "max_contract_period_days": 90
            },
            "mandatory_disclosures": [
                "property_condition",
                "environmental_hazards",
                "zoning_restrictions",
                "homeowners_association",
                "lead_paint_disclosure"
            ]
        },
        "listing_agreement": {
            "required_clauses": [
                "property_description",
                "listing_price",
                "commission_rate",
                "listing_period",
                "marketing_terms",
                "termination_rights"
            ],
            "financial_limits": {
                "max_commission_rate": 0.10,  # 10% maximum
                "min_listing_period_days": 30,
                "max_listing_period_days": 365
            },
            "mandatory_disclosures": [
                "dual_agency_disclosure",
                "commission_structure",
                "marketing_plan",
                "termination_terms"
            ]
        }
    }
    
    rules = compliance_rules.get(document_type, compliance_rules["purchase_agreement"])
    
    # Perform compliance checks
    compliance_results = {
        "overall_compliance": True,
        "compliance_score": 100,
        "issues_found": [],
        "warnings": [],
        "recommendations": []
    }
    
    # Check required clauses
    missing_clauses = []
    for clause in rules["required_clauses"]:
        if clause not in document_data:
            missing_clauses.append(clause)
            compliance_results["issues_found"].append(f"Missing required clause: {clause}")
    
    if missing_clauses:
        compliance_results["overall_compliance"] = False
        compliance_results["compliance_score"] -= len(missing_clauses) * 10
    
    # Check financial limits
    if "financial_limits" in rules:
        financial_checks = rules["financial_limits"]
        
        # Check earnest money limits
        if "earnest_money" in document_data and "max_earnest_money_percent" in financial_checks:
            earnest_money = document_data["earnest_money"]
            purchase_price = document_data.get("purchase_price", 0)
            max_percent = financial_checks["max_earnest_money_percent"]
            
            if purchase_price > 0 and earnest_money > purchase_price * max_percent:
                compliance_results["warnings"].append(f"Earnest money exceeds {max_percent*100}% of purchase price")
                compliance_results["compliance_score"] -= 5
        
        # Check minimum earnest money
        if "earnest_money" in document_data and "min_earnest_money" in financial_checks:
            if document_data["earnest_money"] < financial_checks["min_earnest_money"]:
                compliance_results["issues_found"].append("Earnest money below minimum required amount")
                compliance_results["compliance_score"] -= 10
    
    # Check mandatory disclosures
    missing_disclosures = []
    for disclosure in rules["mandatory_disclosures"]:
        if disclosure not in document_data:
            missing_disclosures.append(disclosure)
            compliance_results["warnings"].append(f"Missing mandatory disclosure: {disclosure}")
    
    if missing_disclosures:
        compliance_results["compliance_score"] -= len(missing_disclosures) * 5
    
    # Check contract timeline
    if "closing_date" in document_data and "contract_date" in document_data:
        try:
            closing_date = datetime.fromisoformat(document_data["closing_date"])
            contract_date = datetime.fromisoformat(document_data["contract_date"])
            days_to_closing = (closing_date - contract_date).days
            
            if days_to_closing > 90:
                compliance_results["warnings"].append("Contract period exceeds 90 days")
                compliance_results["compliance_score"] -= 5
            elif days_to_closing < 14:
                compliance_results["warnings"].append("Contract period less than 14 days")
                compliance_results["compliance_score"] -= 5
        except:
            compliance_results["issues_found"].append("Invalid date format in contract")
            compliance_results["compliance_score"] -= 10
    
    # Generate recommendations
    if compliance_results["compliance_score"] < 90:
        compliance_results["recommendations"].append("Review and address all compliance issues before execution")
    
    if missing_clauses:
        compliance_results["recommendations"].append("Add missing required clauses to ensure legal compliance")
    
    if missing_disclosures:
        compliance_results["recommendations"].append("Include all mandatory disclosures to protect all parties")
    
    if compliance_results["compliance_score"] < 70:
        compliance_results["recommendations"].append("Consider legal review before proceeding")
    
    # Determine compliance status
    if compliance_results["compliance_score"] >= 95:
        compliance_status = "Excellent"
    elif compliance_results["compliance_score"] >= 85:
        compliance_status = "Good"
    elif compliance_results["compliance_score"] >= 70:
        compliance_status = "Fair"
    else:
        compliance_status = "Poor"
    
    return {
        "document_type": document_type,
        "jurisdiction": jurisdiction,
        "compliance_level": compliance_level,
        "compliance_status": compliance_status,
        "compliance_results": compliance_results,
        "validation_summary": {
            "total_checks": len(rules["required_clauses"]) + len(rules["mandatory_disclosures"]) + 3,
            "issues_found": len(compliance_results["issues_found"]),
            "warnings": len(compliance_results["warnings"]),
            "compliance_score": max(0, compliance_results["compliance_score"])
        },
        "legal_requirements": {
            "required_clauses": rules["required_clauses"],
            "mandatory_disclosures": rules["mandatory_disclosures"],
            "financial_limits": rules.get("financial_limits", {})
        },
        "next_steps": {
            "immediate": "Address critical compliance issues" if compliance_results["issues_found"] else "Review warnings and recommendations",
            "follow_up": "Legal review recommended" if compliance_results["compliance_score"] < 70 else "Proceed with execution",
            "deadline": "Complete compliance review before contract execution"
        },
        "validation_date": datetime.now().isoformat()
    }


@tool(
    name="inspector_network",
    description="Inspector and appraiser coordination and scheduling",
    show_result=True,
)
def inspector_network(
    property_data: Dict[str, Any],
    inspection_type: str = "general",
    preferred_date: Optional[str] = None,
    budget_range: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """
    Inspector and appraiser coordination and scheduling.
    
    Args:
        property_data: Property information and location
        inspection_type: Type of inspection (general, pest, radon, mold, structural)
        preferred_date: Preferred inspection date (ISO format)
        budget_range: Budget range for inspection services
        
    Returns:
        Dictionary containing inspector network results and scheduling information
    """
    # Inspector network database (simulated)
    inspector_database = {
        "general": [
            {
                "inspector_id": "GEN001",
                "name": "John Smith",
                "company": "Premier Home Inspections",
                "rating": 4.8,
                "experience_years": 15,
                "specialties": ["residential", "commercial"],
                "service_area": ["downtown", "suburbs"],
                "base_price": 400,
                "availability": ["2024-01-15", "2024-01-16", "2024-01-17"],
                "response_time_hours": 2
            },
            {
                "inspector_id": "GEN002",
                "name": "Sarah Johnson",
                "company": "Thorough Inspections LLC",
                "rating": 4.9,
                "experience_years": 12,
                "specialties": ["residential", "new_construction"],
                "service_area": ["downtown", "north_side"],
                "base_price": 450,
                "availability": ["2024-01-16", "2024-01-18", "2024-01-19"],
                "response_time_hours": 4
            }
        ],
        "pest": [
            {
                "inspector_id": "PEST001",
                "name": "Mike Rodriguez",
                "company": "Eco Pest Control",
                "rating": 4.7,
                "experience_years": 10,
                "specialties": ["termite", "pest_control"],
                "service_area": ["downtown", "suburbs", "north_side"],
                "base_price": 150,
                "availability": ["2024-01-15", "2024-01-17", "2024-01-18"],
                "response_time_hours": 6
            }
        ],
        "radon": [
            {
                "inspector_id": "RAD001",
                "name": "Lisa Chen",
                "company": "Radon Solutions",
                "rating": 4.9,
                "experience_years": 8,
                "specialties": ["radon_testing", "mitigation"],
                "service_area": ["downtown", "suburbs"],
                "base_price": 200,
                "availability": ["2024-01-16", "2024-01-19", "2024-01-20"],
                "response_time_hours": 8
            }
        ]
    }
    
    # Get available inspectors for the inspection type
    available_inspectors = inspector_database.get(inspection_type, [])
    
    # Filter by service area if property location is provided
    property_location = property_data.get("location", "").lower()
    if property_location:
        available_inspectors = [
            inspector for inspector in available_inspectors
            if any(area in property_location for area in inspector["service_area"])
        ]
    
    # Filter by budget if provided
    if budget_range:
        min_budget = budget_range.get("min", 0)
        max_budget = budget_range.get("max", float('inf'))
        available_inspectors = [
            inspector for inspector in available_inspectors
            if min_budget <= inspector["base_price"] <= max_budget
        ]
    
    # Sort by rating and availability
    available_inspectors.sort(key=lambda x: (x["rating"], -x["response_time_hours"]), reverse=True)
    
    # Generate inspection recommendations
    recommendations = []
    if len(available_inspectors) >= 3:
        recommendations.append("Multiple qualified inspectors available")
    elif len(available_inspectors) == 2:
        recommendations.append("Two qualified inspectors available")
    elif len(available_inspectors) == 1:
        recommendations.append("One qualified inspector available")
    else:
        recommendations.append("No qualified inspectors available in the area")
    
    # Generate scheduling options
    scheduling_options = []
    for inspector in available_inspectors[:3]:  # Top 3 inspectors
        for date in inspector["availability"]:
            scheduling_options.append({
                "inspector_id": inspector["inspector_id"],
                "inspector_name": inspector["name"],
                "company": inspector["company"],
                "rating": inspector["rating"],
                "price": inspector["base_price"],
                "available_date": date,
                "estimated_duration": "2-4 hours",
                "response_time": f"{inspector['response_time_hours']} hours"
            })
    
    # Sort scheduling options by date and rating
    scheduling_options.sort(key=lambda x: (x["available_date"], -x["rating"]))
    
    # Generate inspection checklist
    inspection_checklist = {
        "general": [
            "Structural integrity",
            "Electrical systems",
            "Plumbing systems",
            "HVAC systems",
            "Roof and gutters",
            "Foundation and basement",
            "Windows and doors",
            "Appliances",
            "Safety systems"
        ],
        "pest": [
            "Termite inspection",
            "Wood-destroying insects",
            "Rodent activity",
            "Moisture issues",
            "Structural damage assessment"
        ],
        "radon": [
            "Radon level testing",
            "Air quality assessment",
            "Mitigation recommendations",
            "Follow-up testing plan"
        ]
    }
    
    checklist = inspection_checklist.get(inspection_type, inspection_checklist["general"])
    
    return {
        "property_data": property_data,
        "inspection_type": inspection_type,
        "available_inspectors": available_inspectors,
        "scheduling_options": scheduling_options,
        "recommendations": recommendations,
        "inspection_checklist": checklist,
        "network_statistics": {
            "total_inspectors": len(available_inspectors),
            "average_rating": round(np.mean([insp["rating"] for insp in available_inspectors]), 1) if available_inspectors else 0,
            "price_range": {
                "min": min([insp["base_price"] for insp in available_inspectors]) if available_inspectors else 0,
                "max": max([insp["base_price"] for insp in available_inspectors]) if available_inspectors else 0
            },
            "average_response_time": round(np.mean([insp["response_time_hours"] for insp in available_inspectors]), 1) if available_inspectors else 0
        },
        "next_steps": {
            "immediate": "Review available inspectors and scheduling options",
            "follow_up": "Contact selected inspector to confirm appointment",
            "deadline": "Schedule inspection within 10 days of contract execution"
        },
        "created_date": datetime.now().isoformat()
    }


@tool(
    name="inspection_tracker",
    description="Inspection results tracking and negotiation management",
    show_result=True,
)
def inspection_tracker(
    inspection_data: Dict[str, Any],
    property_data: Dict[str, Any],
    negotiation_strategy: str = "standard",
) -> Dict[str, Any]:
    """
    Inspection results tracking and negotiation management.
    
    Args:
        inspection_data: Inspection results and findings
        property_data: Property information and contract details
        negotiation_strategy: Negotiation approach (standard, aggressive, conservative)
        
    Returns:
        Dictionary containing inspection tracking results and negotiation recommendations
    """
    # Extract inspection findings
    findings = inspection_data.get("findings", [])
    overall_condition = inspection_data.get("overall_condition", "good")
    major_issues = inspection_data.get("major_issues", [])
    minor_issues = inspection_data.get("minor_issues", [])
    estimated_repair_costs = inspection_data.get("estimated_repair_costs", 0)
    
    # Categorize issues by severity
    issue_categories = {
        "critical": [],
        "major": [],
        "minor": [],
        "cosmetic": []
    }
    
    for finding in findings:
        severity = finding.get("severity", "minor")
        if severity in issue_categories:
            issue_categories[severity].append(finding)
    
    # Calculate negotiation leverage
    total_repair_cost = estimated_repair_costs
    purchase_price = property_data.get("purchase_price", 0)
    repair_percentage = (total_repair_cost / purchase_price * 100) if purchase_price > 0 else 0
    
    # Determine negotiation strength
    if repair_percentage > 5:
        negotiation_strength = "strong"
        leverage_score = 85
    elif repair_percentage > 2:
        negotiation_strength = "moderate"
        leverage_score = 65
    elif repair_percentage > 0.5:
        negotiation_strength = "weak"
        leverage_score = 45
    else:
        negotiation_strength = "minimal"
        leverage_score = 25
    
    # Generate negotiation recommendations based on strategy
    negotiation_recommendations = []
    
    if negotiation_strategy == "aggressive":
        if repair_percentage > 2:
            negotiation_recommendations.append("Request full repair cost credit or price reduction")
        if len(issue_categories["critical"]) > 0:
            negotiation_recommendations.append("Demand immediate repair of critical issues")
        if len(issue_categories["major"]) > 2:
            negotiation_recommendations.append("Request significant price reduction for multiple major issues")
    
    elif negotiation_strategy == "conservative":
        if repair_percentage > 3:
            negotiation_recommendations.append("Request partial repair cost credit")
        if len(issue_categories["critical"]) > 0:
            negotiation_recommendations.append("Request repair of critical safety issues only")
        negotiation_recommendations.append("Focus on major issues that affect habitability")
    
    else:  # standard strategy
        if repair_percentage > 2:
            negotiation_recommendations.append("Request repair cost credit or price reduction")
        if len(issue_categories["critical"]) > 0:
            negotiation_recommendations.append("Request repair of all critical issues")
        if len(issue_categories["major"]) > 1:
            negotiation_recommendations.append("Request repair or credit for major issues")
    
    # Generate repair priority list
    repair_priorities = []
    
    # Critical issues (must be addressed)
    for issue in issue_categories["critical"]:
        repair_priorities.append({
            "priority": "critical",
            "description": issue.get("description", ""),
            "estimated_cost": issue.get("estimated_cost", 0),
            "timeline": "immediate",
            "negotiation_approach": "demand repair or significant credit"
        })
    
    # Major issues (should be addressed)
    for issue in issue_categories["major"]:
        repair_priorities.append({
            "priority": "major",
            "description": issue.get("description", ""),
            "estimated_cost": issue.get("estimated_cost", 0),
            "timeline": "before closing",
            "negotiation_approach": "request repair or credit"
        })
    
    # Minor issues (nice to have addressed)
    for issue in issue_categories["minor"]:
        repair_priorities.append({
            "priority": "minor",
            "description": issue.get("description", ""),
            "estimated_cost": issue.get("estimated_cost", 0),
            "timeline": "after closing",
            "negotiation_approach": "request credit or accept as-is"
        })
    
    # Generate timeline recommendations
    timeline_recommendations = {
        "immediate_actions": [
            "Review inspection report with client",
            "Prepare negotiation strategy",
            "Contact seller's agent to discuss findings"
        ],
        "within_24_hours": [
            "Submit repair request or price reduction proposal",
            "Schedule follow-up inspection if needed",
            "Update client on negotiation progress"
        ],
        "within_48_hours": [
            "Receive seller's response",
            "Counter-negotiate if necessary",
            "Finalize repair agreements"
        ],
        "before_closing": [
            "Complete agreed-upon repairs",
            "Conduct final walk-through",
            "Verify all issues have been addressed"
        ]
    }
    
    # Calculate risk assessment
    risk_factors = []
    risk_score = 0
    
    if len(issue_categories["critical"]) > 0:
        risk_factors.append("Critical safety issues present")
        risk_score += 40
    
    if repair_percentage > 5:
        risk_factors.append("High repair costs relative to purchase price")
        risk_score += 30
    
    if len(issue_categories["major"]) > 3:
        risk_factors.append("Multiple major issues identified")
        risk_score += 20
    
    if overall_condition == "poor":
        risk_factors.append("Overall property condition is poor")
        risk_score += 25
    
    risk_level = "high" if risk_score > 60 else "medium" if risk_score > 30 else "low"
    
    return {
        "inspection_summary": {
            "overall_condition": overall_condition,
            "total_issues": len(findings),
            "critical_issues": len(issue_categories["critical"]),
            "major_issues": len(issue_categories["major"]),
            "minor_issues": len(issue_categories["minor"]),
            "estimated_repair_costs": total_repair_cost,
            "repair_percentage": round(repair_percentage, 2)
        },
        "negotiation_analysis": {
            "negotiation_strength": negotiation_strength,
            "leverage_score": leverage_score,
            "strategy": negotiation_strategy,
            "recommendations": negotiation_recommendations
        },
        "issue_categories": issue_categories,
        "repair_priorities": repair_priorities,
        "timeline_recommendations": timeline_recommendations,
        "risk_assessment": {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "risk_factors": risk_factors
        },
        "next_steps": {
            "immediate": "Review inspection report and prepare negotiation strategy",
            "follow_up": "Submit repair request within 24 hours",
            "deadline": "Complete negotiations within inspection contingency period"
        },
        "tracking_date": datetime.now().isoformat()
    }


@tool(
    name="lender_integration",
    description="Lender and title company coordination and document management",
    show_result=True,
)
def lender_integration(
    transaction_data: Dict[str, Any],
    lender_info: Dict[str, Any],
    integration_type: str = "loan_processing",
) -> Dict[str, Any]:
    """
    Lender and title company coordination and document management.
    
    Args:
        transaction_data: Transaction and property information
        lender_info: Lender details and loan information
        integration_type: Type of integration (loan_processing, document_management, status_tracking)
        
    Returns:
        Dictionary containing lender integration results and coordination information
    """
    # Lender information
    lender_name = lender_info.get("lender_name", "")
    loan_officer = lender_info.get("loan_officer", "")
    loan_type = lender_info.get("loan_type", "conventional")
    loan_amount = lender_info.get("loan_amount", 0)
    interest_rate = lender_info.get("interest_rate", 0)
    loan_term = lender_info.get("loan_term", 30)
    
    # Transaction details
    purchase_price = transaction_data.get("purchase_price", 0)
    closing_date = transaction_data.get("closing_date", "")
    property_address = transaction_data.get("property_address", "")
    
    # Generate loan processing workflow
    loan_workflow = [
        {
            "step": 1,
            "action": "Loan Application Submitted",
            "status": "completed",
            "timestamp": datetime.now().isoformat(),
            "responsible_party": "buyer",
            "estimated_duration": "1 day"
        },
        {
            "step": 2,
            "action": "Initial Loan Review",
            "status": "in_progress",
            "timestamp": (datetime.now() + timedelta(days=1)).isoformat(),
            "responsible_party": "lender",
            "estimated_duration": "2-3 days"
        },
        {
            "step": 3,
            "action": "Document Collection",
            "status": "pending",
            "timestamp": (datetime.now() + timedelta(days=3)).isoformat(),
            "responsible_party": "buyer",
            "estimated_duration": "3-5 days"
        },
        {
            "step": 4,
            "action": "Underwriting Review",
            "status": "pending",
            "timestamp": (datetime.now() + timedelta(days=7)).isoformat(),
            "responsible_party": "lender",
            "estimated_duration": "5-7 days"
        },
        {
            "step": 5,
            "action": "Appraisal Ordered",
            "status": "pending",
            "timestamp": (datetime.now() + timedelta(days=10)).isoformat(),
            "responsible_party": "lender",
            "estimated_duration": "7-10 days"
        },
        {
            "step": 6,
            "action": "Final Approval",
            "status": "pending",
            "timestamp": (datetime.now() + timedelta(days=20)).isoformat(),
            "responsible_party": "lender",
            "estimated_duration": "2-3 days"
        },
        {
            "step": 7,
            "action": "Clear to Close",
            "status": "pending",
            "timestamp": (datetime.now() + timedelta(days=25)).isoformat(),
            "responsible_party": "lender",
            "estimated_duration": "1 day"
        }
    ]
    
    # Generate required documents list
    required_documents = {
        "buyer_documents": [
            "Pay stubs (last 2 months)",
            "Bank statements (last 2 months)",
            "Tax returns (last 2 years)",
            "W-2 forms (last 2 years)",
            "Employment verification letter",
            "Credit report authorization",
            "Asset statements",
            "Gift letter (if applicable)",
            "Divorce decree (if applicable)",
            "Bankruptcy discharge (if applicable)"
        ],
        "property_documents": [
            "Purchase agreement",
            "Property appraisal",
            "Title insurance commitment",
            "Homeowners insurance policy",
            "Property tax information",
            "HOA documents (if applicable)",
            "Survey or plot plan",
            "Inspection reports"
        ],
        "lender_documents": [
            "Loan estimate",
            "Closing disclosure",
            "Promissory note",
            "Deed of trust/mortgage",
            "Truth in lending disclosure",
            "Flood determination",
            "Lead-based paint disclosure"
        ]
    }
    
    # Calculate loan metrics
    down_payment = purchase_price - loan_amount
    down_payment_percentage = (down_payment / purchase_price * 100) if purchase_price > 0 else 0
    monthly_payment = calculate_monthly_payment(loan_amount, interest_rate, loan_term)
    debt_to_income_ratio = calculate_dti_ratio(monthly_payment, lender_info.get("monthly_income", 0))
    
    # Generate status tracking
    status_tracking = {
        "loan_status": "in_progress",
        "completion_percentage": 15,
        "current_step": "Initial Loan Review",
        "next_milestone": "Document Collection",
        "estimated_completion": (datetime.now() + timedelta(days=25)).isoformat(),
        "risk_factors": [],
        "alerts": []
    }
    
    # Check for potential issues
    if down_payment_percentage < 20:
        status_tracking["risk_factors"].append("Low down payment - PMI required")
        status_tracking["alerts"].append("Consider PMI costs in monthly payment")
    
    if debt_to_income_ratio > 43:
        status_tracking["risk_factors"].append("High debt-to-income ratio")
        status_tracking["alerts"].append("May need additional documentation or co-signer")
    
    if loan_type == "FHA" and down_payment_percentage < 3.5:
        status_tracking["risk_factors"].append("FHA minimum down payment not met")
        status_tracking["alerts"].append("Verify FHA loan requirements")
    
    # Generate coordination tasks
    coordination_tasks = [
        {
            "task": "Schedule appraisal",
            "priority": "high",
            "assigned_to": "lender",
            "due_date": (datetime.now() + timedelta(days=5)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Order title search",
            "priority": "high",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=7)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Collect buyer documents",
            "priority": "medium",
            "assigned_to": "buyer",
            "due_date": (datetime.now() + timedelta(days=10)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Schedule final walk-through",
            "priority": "medium",
            "assigned_to": "agent",
            "due_date": (datetime.now() + timedelta(days=20)).isoformat(),
            "status": "pending"
        }
    ]
    
    return {
        "lender_integration": {
            "integration_type": integration_type,
            "lender_name": lender_name,
            "loan_officer": loan_officer,
            "integration_status": "active"
        },
        "loan_details": {
            "loan_type": loan_type,
            "loan_amount": loan_amount,
            "interest_rate": interest_rate,
            "loan_term": loan_term,
            "down_payment": down_payment,
            "down_payment_percentage": round(down_payment_percentage, 2),
            "monthly_payment": round(monthly_payment, 2),
            "debt_to_income_ratio": round(debt_to_income_ratio, 2)
        },
        "loan_workflow": loan_workflow,
        "required_documents": required_documents,
        "status_tracking": status_tracking,
        "coordination_tasks": coordination_tasks,
        "next_steps": {
            "immediate": "Monitor loan processing progress",
            "follow_up": "Ensure all required documents are submitted",
            "deadline": "Complete loan approval before closing date"
        },
        "integration_date": datetime.now().isoformat()
    }


@tool(
    name="closing_checklist",
    description="Automated closing workflow and document coordination",
    show_result=True,
)
def closing_checklist(
    transaction_data: Dict[str, Any],
    closing_date: str,
    checklist_type: str = "comprehensive",
) -> Dict[str, Any]:
    """
    Automated closing workflow and document coordination.
    
    Args:
        transaction_data: Transaction and property information
        closing_date: Scheduled closing date (ISO format)
        checklist_type: Type of checklist (comprehensive, standard, expedited)
        
    Returns:
        Dictionary containing closing checklist and workflow information
    """
    # Parse closing date
    try:
        closing_datetime = datetime.fromisoformat(closing_date)
        days_to_closing = (closing_datetime - datetime.now()).days
    except:
        closing_datetime = datetime.now() + timedelta(days=30)
        days_to_closing = 30
    
    # Generate comprehensive closing checklist
    closing_checklist_items = {
        "pre_closing_30_days": [
            {
                "item": "Final loan approval received",
                "status": "pending",
                "responsible_party": "lender",
                "priority": "critical",
                "estimated_duration": "1-2 days"
            },
            {
                "item": "Title search completed",
                "status": "pending",
                "responsible_party": "title_company",
                "priority": "critical",
                "estimated_duration": "3-5 days"
            },
            {
                "item": "Homeowners insurance secured",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "high",
                "estimated_duration": "1-2 days"
            },
            {
                "item": "Final walk-through scheduled",
                "status": "pending",
                "responsible_party": "agent",
                "priority": "high",
                "estimated_duration": "1 day"
            }
        ],
        "pre_closing_14_days": [
            {
                "item": "Closing disclosure reviewed",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "critical",
                "estimated_duration": "1 day"
            },
            {
                "item": "Final loan documents prepared",
                "status": "pending",
                "responsible_party": "lender",
                "priority": "critical",
                "estimated_duration": "2-3 days"
            },
            {
                "item": "Title insurance policy issued",
                "status": "pending",
                "responsible_party": "title_company",
                "priority": "high",
                "estimated_duration": "1-2 days"
            },
            {
                "item": "Closing funds wired",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "critical",
                "estimated_duration": "1 day"
            }
        ],
        "pre_closing_7_days": [
            {
                "item": "Final walk-through completed",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "high",
                "estimated_duration": "2 hours"
            },
            {
                "item": "Repair items verified",
                "status": "pending",
                "responsible_party": "agent",
                "priority": "medium",
                "estimated_duration": "1 day"
            },
            {
                "item": "Closing appointment confirmed",
                "status": "pending",
                "responsible_party": "all_parties",
                "priority": "high",
                "estimated_duration": "1 hour"
            },
            {
                "item": "Final documents reviewed",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "critical",
                "estimated_duration": "2-3 hours"
            }
        ],
        "closing_day": [
            {
                "item": "All parties arrive on time",
                "status": "pending",
                "responsible_party": "all_parties",
                "priority": "critical",
                "estimated_duration": "15 minutes"
            },
            {
                "item": "Final document review",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "critical",
                "estimated_duration": "30 minutes"
            },
            {
                "item": "Sign all closing documents",
                "status": "pending",
                "responsible_party": "buyer",
                "priority": "critical",
                "estimated_duration": "45 minutes"
            },
            {
                "item": "Funds disbursed",
                "status": "pending",
                "responsible_party": "title_company",
                "priority": "critical",
                "estimated_duration": "15 minutes"
            },
            {
                "item": "Keys and possession transferred",
                "status": "pending",
                "responsible_party": "seller",
                "priority": "high",
                "estimated_duration": "15 minutes"
            }
        ]
    }
    
    # Calculate completion status
    total_items = sum(len(items) for items in closing_checklist_items.values())
    completed_items = 0  # This would be calculated based on actual status
    
    # Generate risk assessment
    risk_factors = []
    risk_score = 0
    
    if days_to_closing < 7:
        risk_factors.append("Less than 7 days to closing")
        risk_score += 30
    
    if days_to_closing < 14:
        risk_factors.append("Limited time for final preparations")
        risk_score += 20
    
    # Check for common closing delays
    if transaction_data.get("loan_type") == "FHA":
        risk_factors.append("FHA loan may require additional processing time")
        risk_score += 15
    
    if transaction_data.get("repair_items", []):
        risk_factors.append("Repair items may delay closing")
        risk_score += 20
    
    risk_level = "high" if risk_score > 50 else "medium" if risk_score > 25 else "low"
    
    # Generate closing timeline
    closing_timeline = {
        "closing_date": closing_date,
        "days_remaining": days_to_closing,
        "estimated_duration": "2-3 hours",
        "location": transaction_data.get("closing_location", "Title Company Office"),
        "attendees": [
            "Buyer",
            "Seller",
            "Buyer's Agent",
            "Seller's Agent",
            "Title Company Representative",
            "Lender Representative (if required)"
        ]
    }
    
    # Generate post-closing tasks
    post_closing_tasks = [
        {
            "task": "Record deed with county",
            "responsible_party": "title_company",
            "due_date": (closing_datetime + timedelta(days=1)).isoformat(),
            "priority": "high"
        },
        {
            "task": "Update property ownership records",
            "responsible_party": "buyer",
            "due_date": (closing_datetime + timedelta(days=7)).isoformat(),
            "priority": "medium"
        },
        {
            "task": "Transfer utilities",
            "responsible_party": "buyer",
            "due_date": (closing_datetime + timedelta(days=3)).isoformat(),
            "priority": "high"
        },
        {
            "task": "Change locks and security codes",
            "responsible_party": "buyer",
            "due_date": (closing_datetime + timedelta(days=1)).isoformat(),
            "priority": "high"
        }
    ]
    
    return {
        "closing_checklist": closing_checklist_items,
        "closing_timeline": closing_timeline,
        "completion_status": {
            "total_items": total_items,
            "completed_items": completed_items,
            "completion_percentage": round((completed_items / total_items * 100), 1) if total_items > 0 else 0
        },
        "risk_assessment": {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "risk_factors": risk_factors
        },
        "post_closing_tasks": post_closing_tasks,
        "checklist_type": checklist_type,
        "next_steps": {
            "immediate": "Review and prioritize remaining checklist items",
            "follow_up": "Monitor progress on critical items",
            "deadline": f"Complete all items before {closing_date}"
        },
        "created_date": datetime.now().isoformat()
    }


# Helper functions
def calculate_monthly_payment(loan_amount: float, interest_rate: float, loan_term: int) -> float:
    """Calculate monthly mortgage payment"""
    if interest_rate == 0:
        return loan_amount / (loan_term * 12)
    
    monthly_rate = interest_rate / 100 / 12
    num_payments = loan_term * 12
    
    if monthly_rate == 0:
        return loan_amount / num_payments
    
    monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate) ** num_payments) / ((1 + monthly_rate) ** num_payments - 1)
    return monthly_payment


def calculate_dti_ratio(monthly_payment: float, monthly_income: float) -> float:
    """Calculate debt-to-income ratio"""
    if monthly_income == 0:
        return 0
    return (monthly_payment / monthly_income) * 100
