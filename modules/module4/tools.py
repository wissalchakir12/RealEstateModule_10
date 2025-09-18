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


@tool(
    name="risk_assessment_analyzer",
    description="Comprehensive transaction risk assessment and mitigation planning",
    show_result=True,
)
def risk_assessment_analyzer(
    transaction_data: Dict[str, Any],
    property_data: Dict[str, Any],
    market_conditions: Dict[str, Any],
    assessment_type: str = "comprehensive",
) -> Dict[str, Any]:
    """
    Comprehensive transaction risk assessment and mitigation planning.
    
    Args:
        transaction_data: Transaction details and terms
        property_data: Property information and condition
        market_conditions: Current market conditions and trends
        assessment_type: Type of assessment (comprehensive, financial, legal, market)
        
    Returns:
        Dictionary containing risk assessment results and mitigation strategies
    """
    # Extract key transaction data
    purchase_price = transaction_data.get("purchase_price", 0)
    loan_amount = transaction_data.get("loan_amount", 0)
    down_payment = transaction_data.get("down_payment", 0)
    closing_date = transaction_data.get("closing_date", "")
    property_type = property_data.get("property_type", "residential")
    property_age = property_data.get("property_age", 0)
    property_condition = property_data.get("property_condition", "good")
    
    # Initialize risk assessment
    risk_assessment = {
        "overall_risk_score": 0,
        "risk_level": "low",
        "risk_categories": {},
        "mitigation_strategies": [],
        "recommendations": []
    }
    
    # Financial Risk Assessment
    financial_risks = []
    financial_risk_score = 0
    
    # Down payment risk
    down_payment_percentage = (down_payment / purchase_price * 100) if purchase_price > 0 else 0
    if down_payment_percentage < 5:
        financial_risks.append("Very low down payment - high LTV risk")
        financial_risk_score += 30
    elif down_payment_percentage < 10:
        financial_risks.append("Low down payment - moderate LTV risk")
        financial_risk_score += 20
    elif down_payment_percentage < 20:
        financial_risks.append("Moderate down payment - PMI required")
        financial_risk_score += 10
    
    # Loan-to-value risk
    ltv_ratio = (loan_amount / purchase_price * 100) if purchase_price > 0 else 0
    if ltv_ratio > 95:
        financial_risks.append("Very high LTV ratio - significant default risk")
        financial_risk_score += 25
    elif ltv_ratio > 90:
        financial_risks.append("High LTV ratio - elevated default risk")
        financial_risk_score += 15
    
    # Market Risk Assessment
    market_risks = []
    market_risk_score = 0
    
    market_trend = market_conditions.get("trend", "stable")
    market_volatility = market_conditions.get("volatility", "low")
    
    if market_trend == "declining":
        market_risks.append("Declining market conditions - value depreciation risk")
        market_risk_score += 25
    elif market_trend == "volatile":
        market_risks.append("Volatile market conditions - price fluctuation risk")
        market_risk_score += 15
    
    if market_volatility == "high":
        market_risks.append("High market volatility - uncertain value stability")
        market_risk_score += 20
    
    # Property Risk Assessment
    property_risks = []
    property_risk_score = 0
    
    if property_age > 50:
        property_risks.append("Older property - potential maintenance and repair costs")
        property_risk_score += 15
    elif property_age > 30:
        property_risks.append("Mature property - moderate maintenance risk")
        property_risk_score += 10
    
    if property_condition == "poor":
        property_risks.append("Poor property condition - significant repair costs")
        property_risk_score += 30
    elif property_condition == "fair":
        property_risks.append("Fair property condition - moderate repair needs")
        property_risk_score += 15
    
    # Legal and Title Risk Assessment
    legal_risks = []
    legal_risk_score = 0
    
    # Check for common legal risks
    if transaction_data.get("short_sale", False):
        legal_risks.append("Short sale transaction - extended timeline and approval risk")
        legal_risk_score += 20
    
    if transaction_data.get("foreclosure", False):
        legal_risks.append("Foreclosure property - potential title and condition issues")
        legal_risk_score += 25
    
    if transaction_data.get("probate", False):
        legal_risks.append("Probate sale - extended timeline and court approval required")
        legal_risk_score += 15
    
    # Timeline Risk Assessment
    timeline_risks = []
    timeline_risk_score = 0
    
    try:
        closing_datetime = datetime.fromisoformat(closing_date)
        days_to_closing = (closing_datetime - datetime.now()).days
        
        if days_to_closing < 14:
            timeline_risks.append("Very tight closing timeline - high delay risk")
            timeline_risk_score += 25
        elif days_to_closing < 21:
            timeline_risks.append("Tight closing timeline - moderate delay risk")
            timeline_risk_score += 15
        elif days_to_closing > 60:
            timeline_risks.append("Extended closing timeline - market condition risk")
            timeline_risk_score += 10
    except:
        timeline_risks.append("Invalid closing date - timeline uncertainty")
        timeline_risk_score += 20
    
    # Calculate overall risk score
    total_risk_score = financial_risk_score + market_risk_score + property_risk_score + legal_risk_score + timeline_risk_score
    risk_assessment["overall_risk_score"] = min(100, total_risk_score)
    
    # Determine risk level
    if total_risk_score >= 70:
        risk_assessment["risk_level"] = "high"
    elif total_risk_score >= 40:
        risk_assessment["risk_level"] = "medium"
    else:
        risk_assessment["risk_level"] = "low"
    
    # Compile risk categories
    risk_assessment["risk_categories"] = {
        "financial": {
            "score": financial_risk_score,
            "risks": financial_risks,
            "weight": 30
        },
        "market": {
            "score": market_risk_score,
            "risks": market_risks,
            "weight": 25
        },
        "property": {
            "score": property_risk_score,
            "risks": property_risks,
            "weight": 25
        },
        "legal": {
            "score": legal_risk_score,
            "risks": legal_risks,
            "weight": 15
        },
        "timeline": {
            "score": timeline_risk_score,
            "risks": timeline_risks,
            "weight": 5
        }
    }
    
    # Generate mitigation strategies
    mitigation_strategies = []
    
    if financial_risk_score > 20:
        mitigation_strategies.extend([
            "Consider additional down payment to reduce LTV ratio",
            "Obtain mortgage insurance to protect against default",
            "Verify buyer's financial stability and employment"
        ])
    
    if market_risk_score > 15:
        mitigation_strategies.extend([
            "Monitor market conditions closely during transaction",
            "Consider price adjustment clauses for market volatility",
            "Evaluate property value stability in current market"
        ])
    
    if property_risk_score > 15:
        mitigation_strategies.extend([
            "Conduct thorough property inspection",
            "Obtain detailed repair estimates",
            "Consider property condition contingencies"
        ])
    
    if legal_risk_score > 10:
        mitigation_strategies.extend([
            "Engage legal counsel for complex transactions",
            "Verify clear title and resolve any liens",
            "Allow additional time for legal processes"
        ])
    
    if timeline_risk_score > 10:
        mitigation_strategies.extend([
            "Create detailed timeline with buffer periods",
            "Identify potential delay factors early",
            "Have contingency plans for timeline extensions"
        ])
    
    risk_assessment["mitigation_strategies"] = mitigation_strategies
    
    # Generate recommendations
    recommendations = []
    
    if risk_assessment["risk_level"] == "high":
        recommendations.extend([
            "Proceed with extreme caution - consider transaction alternatives",
            "Implement all available mitigation strategies",
            "Engage additional professionals for risk management"
        ])
    elif risk_assessment["risk_level"] == "medium":
        recommendations.extend([
            "Implement key mitigation strategies",
            "Monitor risk factors throughout transaction",
            "Have contingency plans ready"
        ])
    else:
        recommendations.extend([
            "Proceed with standard due diligence",
            "Monitor for any emerging risk factors",
            "Maintain standard transaction protocols"
        ])
    
    risk_assessment["recommendations"] = recommendations
    
    return {
        "transaction_data": transaction_data,
        "property_data": property_data,
        "market_conditions": market_conditions,
        "assessment_type": assessment_type,
        "risk_assessment": risk_assessment,
        "risk_summary": {
            "overall_risk_score": risk_assessment["overall_risk_score"],
            "risk_level": risk_assessment["risk_level"],
            "primary_risk_factors": [
                max(risk_assessment["risk_categories"].items(), key=lambda x: x[1]["score"])[0]
            ],
            "recommended_action": "proceed_with_caution" if risk_assessment["risk_level"] in ["medium", "high"] else "proceed_normally"
        },
        "next_steps": {
            "immediate": "Review risk assessment with all parties",
            "follow_up": "Implement appropriate mitigation strategies",
            "monitoring": "Continuously monitor risk factors throughout transaction"
        },
        "assessment_date": datetime.now().isoformat()
    }


@tool(
    name="escrow_coordinator",
    description="Escrow account management and fund tracking coordination",
    show_result=True,
)
def escrow_coordinator(
    transaction_data: Dict[str, Any],
    escrow_requirements: Dict[str, Any],
    fund_sources: List[Dict[str, Any]],
    coordination_type: str = "comprehensive",
) -> Dict[str, Any]:
    """
    Escrow account management and fund tracking coordination.
    
    Args:
        transaction_data: Transaction details and financial terms
        escrow_requirements: Escrow account requirements and conditions
        fund_sources: List of fund sources and amounts
        coordination_type: Type of coordination (comprehensive, fund_tracking, disbursement)
        
    Returns:
        Dictionary containing escrow coordination results and fund management information
    """
    # Extract transaction financial data
    purchase_price = transaction_data.get("purchase_price", 0)
    earnest_money = transaction_data.get("earnest_money", 0)
    down_payment = transaction_data.get("down_payment", 0)
    closing_costs = transaction_data.get("closing_costs", 0)
    prepaid_items = transaction_data.get("prepaid_items", 0)
    
    # Calculate total funds needed
    total_funds_needed = down_payment + closing_costs + prepaid_items
    
    # Track fund sources
    fund_tracking = {
        "earnest_money": {
            "amount": earnest_money,
            "status": "deposited",
            "source": "buyer",
            "account": "escrow_account",
            "verification_date": datetime.now().isoformat()
        },
        "down_payment": {
            "amount": down_payment,
            "status": "pending",
            "source": "buyer",
            "account": "buyer_account",
            "verification_required": True
        },
        "closing_costs": {
            "amount": closing_costs,
            "status": "pending",
            "source": "buyer",
            "account": "buyer_account",
            "verification_required": True
        },
        "prepaid_items": {
            "amount": prepaid_items,
            "status": "pending",
            "source": "buyer",
            "account": "buyer_account",
            "verification_required": True
        }
    }
    
    # Generate escrow account setup
    escrow_account_setup = {
        "account_type": "real_estate_escrow",
        "account_holder": "title_company",
        "initial_deposit": earnest_money,
        "account_balance": earnest_money,
        "required_balance": total_funds_needed,
        "shortfall": max(0, total_funds_needed - earnest_money),
        "setup_date": datetime.now().isoformat(),
        "verification_status": "pending"
    }
    
    # Generate fund verification checklist
    fund_verification_checklist = [
        {
            "item": "Earnest money deposit verification",
            "amount": earnest_money,
            "status": "completed",
            "verification_date": datetime.now().isoformat(),
            "responsible_party": "title_company"
        },
        {
            "item": "Down payment funds verification",
            "amount": down_payment,
            "status": "pending",
            "verification_required": "bank_statements",
            "responsible_party": "buyer",
            "due_date": (datetime.now() + timedelta(days=7)).isoformat()
        },
        {
            "item": "Closing costs funds verification",
            "amount": closing_costs,
            "status": "pending",
            "verification_required": "cash_to_close_statement",
            "responsible_party": "buyer",
            "due_date": (datetime.now() + timedelta(days=10)).isoformat()
        },
        {
            "item": "Prepaid items funds verification",
            "amount": prepaid_items,
            "status": "pending",
            "verification_required": "insurance_and_tax_documents",
            "responsible_party": "buyer",
            "due_date": (datetime.now() + timedelta(days=14)).isoformat()
        }
    ]
    
    # Generate fund disbursement plan
    fund_disbursement_plan = {
        "disbursement_schedule": [
            {
                "recipient": "seller",
                "amount": purchase_price - down_payment,
                "description": "Net proceeds to seller",
                "disbursement_date": "closing_day",
                "method": "wire_transfer"
            },
            {
                "recipient": "lender",
                "amount": down_payment,
                "description": "Down payment to lender",
                "disbursement_date": "closing_day",
                "method": "wire_transfer"
            },
            {
                "recipient": "title_company",
                "amount": closing_costs,
                "description": "Title and closing fees",
                "disbursement_date": "closing_day",
                "method": "wire_transfer"
            },
            {
                "recipient": "insurance_company",
                "amount": prepaid_items,
                "description": "Prepaid insurance and taxes",
                "disbursement_date": "closing_day",
                "method": "wire_transfer"
            }
        ],
        "total_disbursements": purchase_price + closing_costs + prepaid_items,
        "verification_required": True
    }
    
    # Generate escrow compliance monitoring
    compliance_monitoring = {
        "regulatory_requirements": [
            "RESPA compliance for escrow accounts",
            "State escrow account regulations",
            "Title company escrow procedures",
            "Lender escrow requirements"
        ],
        "compliance_status": "pending_verification",
        "audit_trail": [
            {
                "action": "Escrow account opened",
                "timestamp": datetime.now().isoformat(),
                "amount": earnest_money,
                "responsible_party": "title_company"
            }
        ],
        "next_audit_date": (datetime.now() + timedelta(days=30)).isoformat()
    }
    
    # Generate risk management for escrow
    escrow_risk_management = {
        "fund_availability_risk": {
            "risk_level": "low" if earnest_money >= total_funds_needed * 0.1 else "medium",
            "mitigation": "Verify all fund sources before closing"
        },
        "timing_risk": {
            "risk_level": "medium",
            "mitigation": "Ensure all funds are available 24 hours before closing"
        },
        "compliance_risk": {
            "risk_level": "low",
            "mitigation": "Follow all regulatory requirements and procedures"
        }
    }
    
    # Generate coordination tasks
    coordination_tasks = [
        {
            "task": "Verify earnest money deposit",
            "priority": "high",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=1)).isoformat(),
            "status": "completed"
        },
        {
            "task": "Collect buyer's bank statements",
            "priority": "high",
            "assigned_to": "buyer",
            "due_date": (datetime.now() + timedelta(days=7)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Verify closing cost estimates",
            "priority": "medium",
            "assigned_to": "lender",
            "due_date": (datetime.now() + timedelta(days=10)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Prepare final closing statement",
            "priority": "high",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=14)).isoformat(),
            "status": "pending"
        }
    ]
    
    return {
        "transaction_data": transaction_data,
        "escrow_requirements": escrow_requirements,
        "fund_sources": fund_sources,
        "coordination_type": coordination_type,
        "escrow_account_setup": escrow_account_setup,
        "fund_tracking": fund_tracking,
        "fund_verification_checklist": fund_verification_checklist,
        "fund_disbursement_plan": fund_disbursement_plan,
        "compliance_monitoring": compliance_monitoring,
        "escrow_risk_management": escrow_risk_management,
        "coordination_tasks": coordination_tasks,
        "escrow_summary": {
            "total_funds_needed": total_funds_needed,
            "funds_verified": earnest_money,
            "funds_pending": total_funds_needed - earnest_money,
            "verification_percentage": round((earnest_money / total_funds_needed * 100), 1) if total_funds_needed > 0 else 0
        },
        "next_steps": {
            "immediate": "Verify earnest money deposit and begin fund verification process",
            "follow_up": "Collect and verify all remaining fund sources",
            "deadline": "Complete all fund verifications 24 hours before closing"
        },
        "coordination_date": datetime.now().isoformat()
    }


@tool(
    name="title_lien_resolver",
    description="Title search coordination and lien resolution management",
    show_result=True,
)
def title_lien_resolver(
    property_data: Dict[str, Any],
    title_search_results: Dict[str, Any],
    lien_information: List[Dict[str, Any]],
    resolution_priority: str = "high",
) -> Dict[str, Any]:
    """
    Title search coordination and lien resolution management.
    
    Args:
        property_data: Property information and legal description
        title_search_results: Results from title search and examination
        lien_information: List of liens and encumbrances found
        resolution_priority: Priority level for resolution (high, medium, low)
        
    Returns:
        Dictionary containing title resolution results and lien management information
    """
    # Extract property information
    property_address = property_data.get("address", "")
    legal_description = property_data.get("legal_description", "")
    property_type = property_data.get("property_type", "residential")
    
    # Analyze title search results
    title_analysis = {
        "title_status": "clear" if len(lien_information) == 0 else "encumbered",
        "title_issues": [],
        "resolution_required": len(lien_information) > 0,
        "title_insurance_required": True
    }
    
    # Categorize liens by type and priority
    lien_categories = {
        "mortgage_liens": [],
        "tax_liens": [],
        "judgment_liens": [],
        "mechanic_liens": [],
        "hoa_liens": [],
        "other_liens": []
    }
    
    total_lien_amount = 0
    for lien in lien_information:
        lien_type = lien.get("type", "other")
        lien_amount = lien.get("amount", 0)
        total_lien_amount += lien_amount
        
        if lien_type in lien_categories:
            lien_categories[lien_type].append(lien)
        else:
            lien_categories["other_liens"].append(lien)
    
    # Generate lien resolution plan
    lien_resolution_plan = []
    resolution_priority_order = ["tax_liens", "mortgage_liens", "judgment_liens", "mechanic_liens", "hoa_liens", "other_liens"]
    
    for priority_type in resolution_priority_order:
        for lien in lien_categories[priority_type]:
            resolution_strategy = determine_resolution_strategy(lien, priority_type)
            lien_resolution_plan.append({
                "lien_id": lien.get("id", f"LIEN_{len(lien_resolution_plan)}"),
                "lien_type": lien.get("type", ""),
                "amount": lien.get("amount", 0),
                "priority": priority_type,
                "resolution_strategy": resolution_strategy,
                "estimated_resolution_time": estimate_resolution_time(lien, priority_type),
                "responsible_party": determine_responsible_party(lien, priority_type),
                "status": "pending"
            })
    
    # Generate title insurance requirements
    title_insurance_requirements = {
        "owner_policy_required": True,
        "lender_policy_required": True,
        "coverage_amount": property_data.get("purchase_price", 0),
        "special_endorsements": [],
        "exceptions": []
    }
    
    # Add special endorsements based on property type and liens
    if property_data.get("condo", False):
        title_insurance_requirements["special_endorsements"].append("Condominium endorsement")
    
    if any(lien.get("type") == "hoa" for lien in lien_information):
        title_insurance_requirements["special_endorsements"].append("HOA lien endorsement")
    
    if property_data.get("waterfront", False):
        title_insurance_requirements["special_endorsements"].append("Water rights endorsement")
    
    # Generate title clearance timeline
    title_clearance_timeline = {
        "title_search_completed": datetime.now().isoformat(),
        "lien_resolution_start": (datetime.now() + timedelta(days=1)).isoformat(),
        "estimated_resolution_completion": (datetime.now() + timedelta(days=14)).isoformat(),
        "title_insurance_issuance": (datetime.now() + timedelta(days=21)).isoformat(),
        "clear_title_expected": (datetime.now() + timedelta(days=21)).isoformat()
    }
    
    # Generate risk assessment for title issues
    title_risk_assessment = {
        "overall_risk_level": "high" if total_lien_amount > property_data.get("purchase_price", 0) * 0.1 else "medium" if total_lien_amount > 0 else "low",
        "risk_factors": [],
        "mitigation_strategies": []
    }
    
    if total_lien_amount > property_data.get("purchase_price", 0) * 0.1:
        title_risk_assessment["risk_factors"].append("High lien amount relative to property value")
        title_risk_assessment["mitigation_strategies"].append("Negotiate lien reduction or require seller to clear liens")
    
    if len(lien_categories["tax_liens"]) > 0:
        title_risk_assessment["risk_factors"].append("Tax liens present - potential foreclosure risk")
        title_risk_assessment["mitigation_strategies"].append("Require immediate tax lien resolution")
    
    if len(lien_categories["judgment_liens"]) > 0:
        title_risk_assessment["risk_factors"].append("Judgment liens present - potential collection risk")
        title_risk_assessment["mitigation_strategies"].append("Verify judgment lien validity and resolution")
    
    # Generate coordination tasks
    coordination_tasks = [
        {
            "task": "Review title search results",
            "priority": "high",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=1)).isoformat(),
            "status": "completed"
        },
        {
            "task": "Contact lien holders for resolution",
            "priority": "high",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=3)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Obtain lien release documents",
            "priority": "high",
            "assigned_to": "seller",
            "due_date": (datetime.now() + timedelta(days=7)).isoformat(),
            "status": "pending"
        },
        {
            "task": "Order title insurance policy",
            "priority": "medium",
            "assigned_to": "title_company",
            "due_date": (datetime.now() + timedelta(days=14)).isoformat(),
            "status": "pending"
        }
    ]
    
    return {
        "property_data": property_data,
        "title_search_results": title_search_results,
        "lien_information": lien_information,
        "resolution_priority": resolution_priority,
        "title_analysis": title_analysis,
        "lien_categories": lien_categories,
        "lien_resolution_plan": lien_resolution_plan,
        "title_insurance_requirements": title_insurance_requirements,
        "title_clearance_timeline": title_clearance_timeline,
        "title_risk_assessment": title_risk_assessment,
        "coordination_tasks": coordination_tasks,
        "resolution_summary": {
            "total_liens": len(lien_information),
            "total_lien_amount": total_lien_amount,
            "liens_resolved": 0,
            "liens_pending": len(lien_information),
            "resolution_percentage": 0
        },
        "next_steps": {
            "immediate": "Begin lien resolution process with highest priority liens",
            "follow_up": "Monitor resolution progress and obtain release documents",
            "deadline": "Complete all lien resolutions before closing"
        },
        "resolution_date": datetime.now().isoformat()
    }


# Helper functions for title_lien_resolver
def determine_resolution_strategy(lien: Dict[str, Any], lien_type: str) -> str:
    """Determine the best resolution strategy for a specific lien"""
    if lien_type == "tax_liens":
        return "Pay off tax lien or negotiate payment plan"
    elif lien_type == "mortgage_liens":
        return "Pay off mortgage or obtain subordination agreement"
    elif lien_type == "judgment_liens":
        return "Satisfy judgment or obtain lien release"
    elif lien_type == "mechanic_liens":
        return "Resolve construction dispute or obtain lien waiver"
    elif lien_type == "hoa_liens":
        return "Pay HOA fees or negotiate payment plan"
    else:
        return "Review lien validity and negotiate resolution"


def estimate_resolution_time(lien: Dict[str, Any], lien_type: str) -> str:
    """Estimate the time required to resolve a specific lien"""
    if lien_type == "tax_liens":
        return "3-5 business days"
    elif lien_type == "mortgage_liens":
        return "5-10 business days"
    elif lien_type == "judgment_liens":
        return "7-14 business days"
    elif lien_type == "mechanic_liens":
        return "10-21 business days"
    elif lien_type == "hoa_liens":
        return "2-5 business days"
    else:
        return "5-14 business days"


def determine_responsible_party(lien: Dict[str, Any], lien_type: str) -> str:
    """Determine the responsible party for resolving a specific lien"""
    if lien_type in ["tax_liens", "hoa_liens"]:
        return "seller"
    elif lien_type == "mortgage_liens":
        return "seller_and_lender"
    elif lien_type in ["judgment_liens", "mechanic_liens"]:
        return "seller_and_title_company"
    else:
        return "title_company"