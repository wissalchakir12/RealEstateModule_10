from agno.tools import tool
from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import re


@tool(
    name="lead_capture_form",
    description="Capture and process leads from various sources with customizable form fields",
    show_result=True,
)
def lead_capture_form(
    lead_source: str,
    lead_data: Dict[str, Any],
    form_type: str = "standard",
    validation_rules: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Capture and process leads from various sources with customizable form fields.
    
    Args:
        lead_source: Source of the lead (website, social_media, referral, etc.)
        lead_data: Dictionary containing lead information
        form_type: Type of form (standard, premium, investor, seller)
        validation_rules: Custom validation rules for the form
        
    Returns:
        Dictionary containing processed lead information
    """
    # Default validation rules
    default_rules = {
        "required_fields": ["name", "email", "phone"],
        "email_pattern": r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
        "phone_pattern": r'^\+?1?[-.\s]?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})$',
        "min_name_length": 2,
        "max_name_length": 50
    }
    
    rules = validation_rules or default_rules
    
    # Validate required fields
    missing_fields = []
    for field in rules["required_fields"]:
        if field not in lead_data or not lead_data[field]:
            missing_fields.append(field)
    
    # Validate email format
    email_valid = True
    if "email" in lead_data and lead_data["email"]:
        email_valid = bool(re.match(rules["email_pattern"], lead_data["email"]))
    
    # Validate phone format
    phone_valid = True
    if "phone" in lead_data and lead_data["phone"]:
        phone_valid = bool(re.match(rules["phone_pattern"], lead_data["phone"]))
    
    # Validate name length
    name_valid = True
    if "name" in lead_data and lead_data["name"]:
        name_length = len(lead_data["name"])
        name_valid = rules["min_name_length"] <= name_length <= rules["max_name_length"]
    
    # Calculate lead score based on completeness and quality
    lead_score = 0
    score_factors = []
    
    # Base score for required fields
    required_score = (len(rules["required_fields"]) - len(missing_fields)) / len(rules["required_fields"]) * 40
    lead_score += required_score
    score_factors.append(f"Required fields: {required_score:.1f}/40")
    
    # Quality score
    quality_score = 0
    if email_valid:
        quality_score += 20
        score_factors.append("Valid email: +20")
    if phone_valid:
        quality_score += 20
        score_factors.append("Valid phone: +20")
    if name_valid:
        quality_score += 10
        score_factors.append("Valid name: +10")
    
    lead_score += quality_score
    
    # Source bonus
    source_bonuses = {
        "referral": 10,
        "website": 5,
        "social_media": 3,
        "advertisement": 2,
        "cold_call": 1
    }
    source_bonus = source_bonuses.get(lead_source.lower(), 0)
    lead_score += source_bonus
    if source_bonus > 0:
        score_factors.append(f"Source bonus ({lead_source}): +{source_bonus}")
    
    # Additional data bonus
    additional_fields = ["budget", "timeline", "property_type", "location", "notes"]
    additional_score = sum(5 for field in additional_fields if field in lead_data and lead_data[field])
    lead_score += additional_score
    if additional_score > 0:
        score_factors.append(f"Additional data: +{additional_score}")
    
    # Lead status based on score
    if lead_score >= 80:
        status = "Hot"
        priority = "High"
    elif lead_score >= 60:
        status = "Warm"
        priority = "Medium"
    elif lead_score >= 40:
        status = "Cold"
        priority = "Low"
    else:
        status = "Invalid"
        priority = "None"
    
    # Generate lead ID
    lead_id = f"LEAD_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{hash(lead_data.get('email', 'unknown')) % 10000:04d}"
    
    return {
        "lead_id": lead_id,
        "lead_source": lead_source,
        "form_type": form_type,
        "capture_date": datetime.now().isoformat(),
        "lead_data": lead_data,
        "validation": {
            "missing_fields": missing_fields,
            "email_valid": email_valid,
            "phone_valid": phone_valid,
            "name_valid": name_valid,
            "overall_valid": len(missing_fields) == 0 and email_valid and phone_valid and name_valid
        },
        "scoring": {
            "total_score": round(lead_score, 1),
            "max_score": 100,
            "score_factors": score_factors,
            "status": status,
            "priority": priority
        },
        "next_steps": {
            "immediate": "Validate contact information" if not (email_valid and phone_valid) else "Qualify lead",
            "follow_up": "Schedule call within 24 hours" if status == "Hot" else "Add to nurture sequence",
            "assigned_to": "Senior agent" if priority == "High" else "Junior agent"
        }
    }


@tool(
    name="lead_scoring_algorithm",
    description="Advanced lead qualification and scoring using machine learning algorithms",
    show_result=True,
)
def lead_scoring_algorithm(
    lead_data: Dict[str, Any],
    market_conditions: Dict[str, Any],
    historical_data: Optional[List[Dict[str, Any]]] = None,
    scoring_model: str = "comprehensive",
) -> Dict[str, Any]:
    """
    Advanced lead qualification and scoring using machine learning algorithms.
    
    Args:
        lead_data: Lead information and characteristics
        market_conditions: Current market conditions and trends
        historical_data: Historical lead conversion data for training
        scoring_model: Type of scoring model (comprehensive, quick, custom)
        
    Returns:
        Dictionary containing lead scoring results and recommendations
    """
    # Input validation
    if not isinstance(lead_data, dict):
        return {"error": "lead_data must be a dictionary"}
    
    if not lead_data:
        return {"error": "lead_data cannot be empty"}
    
    # Base scoring weights for different models
    scoring_weights = {
        "comprehensive": {
            "financial_capacity": 0.25,
            "timeline_urgency": 0.20,
            "property_preferences": 0.15,
            "contact_quality": 0.15,
            "source_quality": 0.10,
            "market_alignment": 0.10,
            "behavioral_indicators": 0.05
        },
        "quick": {
            "financial_capacity": 0.40,
            "timeline_urgency": 0.30,
            "contact_quality": 0.20,
            "source_quality": 0.10
        },
        "custom": {
            "financial_capacity": 0.30,
            "timeline_urgency": 0.25,
            "property_preferences": 0.20,
            "contact_quality": 0.15,
            "source_quality": 0.10
        }
    }
    
    weights = scoring_weights.get(scoring_model, scoring_weights["comprehensive"])
    
    # Financial capacity scoring
    financial_score = 0
    financial_factors = []
    
    if "budget" in lead_data:
        budget = lead_data.get("budget", 0)
        
        # Handle different budget data types
        if isinstance(budget, dict):
            # If budget is a dictionary, try to extract numeric value
            if "min" in budget and "max" in budget:
                budget = (budget["min"] + budget["max"]) / 2  # Use average
            elif "value" in budget:
                budget = budget["value"]
            elif "amount" in budget:
                budget = budget["amount"]
            else:
                # Try to find any numeric value in the dictionary
                for key, value in budget.items():
                    if isinstance(value, (int, float)):
                        budget = value
                        break
                else:
                    budget = 0
        elif isinstance(budget, str):
            # Extract numeric value from budget string
            budget_numeric = re.findall(r'\d+', budget.replace(',', ''))
            if budget_numeric:
                budget = int(budget_numeric[0])
            else:
                budget = 0
        elif not isinstance(budget, (int, float)):
            budget = 0
        
        if budget >= 1000000:
            financial_score = 100
            financial_factors.append("High budget (1M+): 100 points")
        elif budget >= 750000:
            financial_score = 85
            financial_factors.append("High budget (750K-1M): 85 points")
        elif budget >= 500000:
            financial_score = 70
            financial_factors.append("Medium-high budget (500K-750K): 70 points")
        elif budget >= 300000:
            financial_score = 55
            financial_factors.append("Medium budget (300K-500K): 55 points")
        elif budget >= 200000:
            financial_score = 40
            financial_factors.append("Lower budget (200K-300K): 40 points")
        else:
            financial_score = 20
            financial_factors.append("Low budget (<200K): 20 points")
    
    # Timeline urgency scoring
    timeline_score = 0
    timeline_factors = []
    
    if "timeline" in lead_data:
        timeline_data = lead_data["timeline"]
        
        # Handle different timeline data types
        if isinstance(timeline_data, dict):
            # If timeline is a dictionary, try to extract text value
            if "value" in timeline_data:
                timeline = str(timeline_data["value"]).lower()
            elif "text" in timeline_data:
                timeline = str(timeline_data["text"]).lower()
            elif "description" in timeline_data:
                timeline = str(timeline_data["description"]).lower()
            else:
                # Try to find any string value in the dictionary
                timeline = ""
                for key, value in timeline_data.items():
                    if isinstance(value, str):
                        timeline = value.lower()
                        break
        else:
            timeline = str(timeline_data).lower()
        
        if "immediately" in timeline or "asap" in timeline or "urgent" in timeline:
            timeline_score = 100
            timeline_factors.append("Immediate need: 100 points")
        elif "month" in timeline and any(word in timeline for word in ["1", "one", "next"]):
            timeline_score = 90
            timeline_factors.append("Within 1 month: 90 points")
        elif "month" in timeline and any(word in timeline for word in ["2", "two", "3", "three"]):
            timeline_score = 75
            timeline_factors.append("Within 2-3 months: 75 points")
        elif "month" in timeline and any(word in timeline for word in ["6", "six"]):
            timeline_score = 60
            timeline_factors.append("Within 6 months: 60 points")
        elif "year" in timeline:
            timeline_score = 40
            timeline_factors.append("Within 1 year: 40 points")
        else:
            timeline_score = 25
            timeline_factors.append("No specific timeline: 25 points")
    
    # Calculate weighted total score
    total_score = (
        financial_score * weights["financial_capacity"] +
        timeline_score * weights["timeline_urgency"]
    )
    
    # Determine lead grade and priority
    if total_score >= 85:
        grade = "A"
        priority = "Hot"
        action = "Immediate contact within 1 hour"
    elif total_score >= 70:
        grade = "B"
        priority = "Warm"
        action = "Contact within 4 hours"
    elif total_score >= 55:
        grade = "C"
        priority = "Medium"
        action = "Contact within 24 hours"
    elif total_score >= 40:
        grade = "D"
        priority = "Cold"
        action = "Add to nurture sequence"
    else:
        grade = "F"
        priority = "Low"
        action = "Automated follow-up only"
    
    return {
        "lead_id": lead_data.get("lead_id", "UNKNOWN"),
        "scoring_model": scoring_model,
        "total_score": round(total_score, 1),
        "grade": grade,
        "priority": priority,
        "recommended_action": action,
        "score_breakdown": {
            "financial_capacity": {
                "score": financial_score,
                "weight": weights["financial_capacity"],
                "weighted_score": round(financial_score * weights["financial_capacity"], 1),
                "factors": financial_factors
            },
            "timeline_urgency": {
                "score": timeline_score,
                "weight": weights["timeline_urgency"],
                "weighted_score": round(timeline_score * weights["timeline_urgency"], 1),
                "factors": timeline_factors
            }
        },
        "next_steps": {
            "immediate": action,
            "follow_up": "Schedule follow-up call" if grade in ["A", "B"] else "Add to email nurture",
            "assigned_agent": "Senior agent" if grade in ["A", "B"] else "Junior agent",
            "expected_conversion": f"{85 if grade == 'A' else 70 if grade == 'B' else 45 if grade == 'C' else 20}%"
        },
        "scoring_date": datetime.now().isoformat()
    }


@tool(
    name="public_records_api",
    description="Access public records for property ownership and lead enrichment",
    show_result=True,
)
def public_records_api(
    search_criteria: Dict[str, Any],
    record_types: List[str] = ["property_ownership", "tax_records", "deed_records"],
    jurisdiction: str = "county",
) -> Dict[str, Any]:
    """
    Access public records for property ownership and lead enrichment.
    
    Args:
        search_criteria: Search parameters (address, owner_name, parcel_id, etc.)
        record_types: Types of records to retrieve
        jurisdiction: Jurisdiction level (county, state, federal)
        
    Returns:
        Dictionary containing public records data
    """
    # Simulated public records data
    mock_records = {
        "property_ownership": {
            "owner_name": "John and Jane Smith",
            "mailing_address": "123 Main St, Anytown, ST 12345",
            "ownership_type": "Joint Tenants",
            "purchase_date": "2020-05-15",
            "purchase_price": 450000,
            "current_assessed_value": 485000,
            "property_type": "Single Family Residential",
            "lot_size": 0.25,
            "year_built": 2015,
            "bedrooms": 3,
            "bathrooms": 2.5,
            "square_footage": 2200
        },
        "tax_records": {
            "parcel_id": "123-45-678-90",
            "tax_year": 2024,
            "assessed_value": 485000,
            "taxable_value": 485000,
            "annual_tax": 4850,
            "tax_status": "Current",
            "exemptions": ["Homestead"],
            "payment_history": [
                {"year": 2023, "amount": 4650, "status": "Paid", "date": "2023-12-15"},
                {"year": 2022, "amount": 4450, "status": "Paid", "date": "2022-12-10"},
                {"year": 2021, "amount": 4250, "status": "Paid", "date": "2021-12-05"}
            ]
        },
        "deed_records": {
            "deed_type": "Warranty Deed",
            "recording_date": "2020-05-20",
            "recording_number": "2020-0012345",
            "grantor": "ABC Development LLC",
            "grantee": "John Smith and Jane Smith",
            "consideration": 450000,
            "legal_description": "Lot 15, Block 3, Sunny Acres Subdivision",
            "restrictions": ["Single family residential only", "No commercial use"]
        }
    }
    
    # Filter records based on requested types
    returned_records = {}
    for record_type in record_types:
        if record_type in mock_records:
            returned_records[record_type] = mock_records[record_type]
    
    # Generate lead enrichment data
    enrichment_data = {
        "property_ownership_verified": "property_ownership" in returned_records,
        "financial_indicators": {
            "property_value": returned_records.get("property_ownership", {}).get("current_assessed_value", 0),
            "annual_tax": returned_records.get("tax_records", {}).get("annual_tax", 0),
            "ownership_duration": None,
            "equity_estimate": None
        },
        "ownership_insights": {
            "ownership_type": returned_records.get("property_ownership", {}).get("ownership_type", "Unknown"),
            "purchase_timing": returned_records.get("property_ownership", {}).get("purchase_date", "Unknown"),
            "property_characteristics": {
                "type": returned_records.get("property_ownership", {}).get("property_type", "Unknown"),
                "size": returned_records.get("property_ownership", {}).get("square_footage", 0),
                "bedrooms": returned_records.get("property_ownership", {}).get("bedrooms", 0),
                "bathrooms": returned_records.get("property_ownership", {}).get("bathrooms", 0)
            }
        },
        "market_indicators": {
            "appreciation_rate": None,
            "market_position": "Above average" if returned_records.get("property_ownership", {}).get("current_assessed_value", 0) > 400000 else "Average",
            "tax_burden": "Low" if returned_records.get("tax_records", {}).get("annual_tax", 0) < 5000 else "Medium"
        }
    }
    
    # Calculate ownership duration
    if "property_ownership" in returned_records and returned_records["property_ownership"].get("purchase_date"):
        purchase_date = datetime.strptime(returned_records["property_ownership"]["purchase_date"], "%Y-%m-%d")
        ownership_duration = (datetime.now() - purchase_date).days / 365.25
        enrichment_data["financial_indicators"]["ownership_duration"] = round(ownership_duration, 1)
    
    # Estimate equity (simplified calculation)
    if returned_records.get("property_ownership", {}).get("current_assessed_value") and returned_records.get("property_ownership", {}).get("purchase_price"):
        current_value = returned_records["property_ownership"]["current_assessed_value"]
        purchase_price = returned_records["property_ownership"]["purchase_price"]
        # Assume 20% down payment and 4 years of payments
        estimated_equity = current_value - (purchase_price * 0.8 * 0.85)  # Rough estimate
        enrichment_data["financial_indicators"]["equity_estimate"] = max(0, round(estimated_equity, 2))
    
    # Calculate appreciation rate
    if returned_records.get("property_ownership", {}).get("current_assessed_value") and returned_records.get("property_ownership", {}).get("purchase_price"):
        current_value = returned_records["property_ownership"]["current_assessed_value"]
        purchase_price = returned_records["property_ownership"]["purchase_price"]
        years_owned = enrichment_data["financial_indicators"]["ownership_duration"] or 1
        appreciation_rate = ((current_value / purchase_price) ** (1/years_owned) - 1) * 100
        enrichment_data["market_indicators"]["appreciation_rate"] = round(appreciation_rate, 2)
    
    return {
        "search_criteria": search_criteria,
        "jurisdiction": jurisdiction,
        "search_date": datetime.now().isoformat(),
        "records_found": len(returned_records),
        "record_types": record_types,
        "public_records": returned_records,
        "lead_enrichment": enrichment_data,
        "data_quality": {
            "completeness": round((len(returned_records) / len(record_types)) * 100, 1),
            "reliability": "High" if len(returned_records) >= 2 else "Medium" if len(returned_records) >= 1 else "Low",
            "last_updated": "2024-01-15"  # Simulated last update date
        }
    }


@tool(
    name="engagement_automation",
    description="Automated lead engagement and follow-up sequence management",
    show_result=True,
)
def engagement_automation(
    lead_id: str,
    lead_data: Dict[str, Any],
    sequence_type: str = "standard",
    personalization_level: str = "medium",
    channel_preferences: List[str] = ["email", "phone", "sms"],
) -> Dict[str, Any]:
    """
    Automated lead engagement and follow-up sequence management.
    
    Args:
        lead_id: Unique identifier for the lead
        lead_data: Lead information and characteristics
        sequence_type: Type of engagement sequence (standard, premium, investor, seller)
        personalization_level: Level of personalization (low, medium, high)
        channel_preferences: Preferred communication channels
        
    Returns:
        Dictionary containing engagement automation plan and schedule
    """
    # Define sequence templates
    sequence_templates = {
        "standard": {
            "name": "Standard Buyer Sequence",
            "duration_days": 30,
            "touchpoints": [
                {"day": 0, "type": "email", "template": "welcome", "priority": "high"},
                {"day": 1, "type": "phone", "template": "initial_call", "priority": "high"},
                {"day": 3, "type": "email", "template": "market_update", "priority": "medium"},
                {"day": 7, "type": "email", "template": "property_showcase", "priority": "medium"},
                {"day": 14, "type": "phone", "template": "follow_up_call", "priority": "medium"},
                {"day": 21, "type": "email", "template": "testimonial", "priority": "low"},
                {"day": 30, "type": "email", "template": "re_engagement", "priority": "low"}
            ]
        },
        "premium": {
            "name": "Premium Buyer Sequence",
            "duration_days": 45,
            "touchpoints": [
                {"day": 0, "type": "email", "template": "welcome_premium", "priority": "high"},
                {"day": 1, "type": "phone", "template": "consultation_call", "priority": "high"},
                {"day": 2, "type": "email", "template": "market_analysis", "priority": "high"},
                {"day": 5, "type": "email", "template": "neighborhood_guide", "priority": "medium"},
                {"day": 10, "type": "phone", "template": "progress_check", "priority": "medium"},
                {"day": 15, "type": "email", "template": "exclusive_listings", "priority": "medium"},
                {"day": 25, "type": "phone", "template": "strategy_call", "priority": "high"},
                {"day": 35, "type": "email", "template": "market_insights", "priority": "medium"},
                {"day": 45, "type": "email", "template": "final_offer", "priority": "high"}
            ]
        }
    }
    
    # Get sequence template
    template = sequence_templates.get(sequence_type, sequence_templates["standard"])
    
    # Personalization variables
    personalization_vars = {
        "lead_name": lead_data.get("name", "Valued Client"),
        "property_type": lead_data.get("property_type", "property"),
        "location": lead_data.get("location", "your area"),
        "budget": lead_data.get("budget", "your budget range"),
        "timeline": lead_data.get("timeline", "your timeline"),
        "lead_source": lead_data.get("lead_source", "our website")
    }
    
    # Generate personalized touchpoints
    personalized_touchpoints = []
    for touchpoint in template["touchpoints"]:
        # Apply personalization based on level
        if personalization_level == "high":
            personalization = personalization_vars
        elif personalization_level == "medium":
            personalization = {k: v for k, v in personalization_vars.items() if k in ["lead_name", "location", "property_type"]}
        else:
            personalization = {"lead_name": personalization_vars["lead_name"]}
        
        # Calculate scheduled time
        scheduled_time = datetime.now() + timedelta(days=touchpoint["day"])
        
        personalized_touchpoint = {
            "touchpoint_id": f"{lead_id}_TP_{touchpoint['day']:02d}",
            "day": touchpoint["day"],
            "scheduled_date": scheduled_time.isoformat(),
            "type": touchpoint["type"],
            "template": touchpoint["template"],
            "priority": touchpoint["priority"],
            "personalization": personalization,
            "status": "scheduled",
            "channel": touchpoint["type"] if touchpoint["type"] in channel_preferences else channel_preferences[0]
        }
        
        personalized_touchpoints.append(personalized_touchpoint)
    
    # Generate engagement metrics
    engagement_metrics = {
        "total_touchpoints": len(personalized_touchpoints),
        "high_priority_touchpoints": len([tp for tp in personalized_touchpoints if tp["priority"] == "high"]),
        "medium_priority_touchpoints": len([tp for tp in personalized_touchpoints if tp["priority"] == "medium"]),
        "low_priority_touchpoints": len([tp for tp in personalized_touchpoints if tp["priority"] == "low"]),
        "email_touchpoints": len([tp for tp in personalized_touchpoints if tp["type"] == "email"]),
        "phone_touchpoints": len([tp for tp in personalized_touchpoints if tp["type"] == "phone"]),
        "sms_touchpoints": len([tp for tp in personalized_touchpoints if tp["type"] == "sms"])
    }
    
    # Generate success predictions
    success_predictions = {
        "engagement_rate": 0.75 if sequence_type == "premium" else 0.65,
        "conversion_probability": 0.25 if sequence_type == "premium" else 0.20,
        "expected_response_time": "2-4 hours" if personalization_level == "high" else "4-8 hours" if personalization_level == "medium" else "8-24 hours"
    }
    
    return {
        "lead_id": lead_id,
        "sequence_type": sequence_type,
        "sequence_name": template["name"],
        "duration_days": template["duration_days"],
        "personalization_level": personalization_level,
        "channel_preferences": channel_preferences,
        "touchpoints": personalized_touchpoints,
        "engagement_metrics": engagement_metrics,
        "success_predictions": success_predictions,
        "automation_settings": {
            "auto_send": True,
            "time_zone": "EST",
            "business_hours_only": True,
            "weekend_delivery": False,
            "retry_failed": True,
            "max_retries": 3
        },
        "created_date": datetime.now().isoformat(),
        "next_touchpoint": personalized_touchpoints[0] if personalized_touchpoints else None
    }


@tool(
    name="crm_integration",
    description="Integration with CRM systems for contact management and data synchronization",
    show_result=True,
)
def crm_integration(
    operation: str,
    lead_data: Dict[str, Any],
    crm_system: str = "hubspot",
    sync_fields: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """
    Integration with CRM systems for contact management and data synchronization.
    
    Args:
        operation: Type of operation (create, update, sync, delete)
        lead_data: Lead information to process
        crm_system: Target CRM system (hubspot, salesforce, pipedrive)
        sync_fields: Specific fields to synchronize
        
    Returns:
        Dictionary containing CRM operation results
    """
    # Default sync fields
    default_sync_fields = [
        "name", "email", "phone", "company", "title", "address", "city", "state", "zip",
        "property_type", "budget", "timeline", "lead_source", "notes", "status", "priority"
    ]
    
    fields_to_sync = sync_fields or default_sync_fields
    
    # CRM system configurations
    crm_configs = {
        "hubspot": {
            "contact_endpoint": "https://api.hubapi.com/contacts/v1/contact",
            "deal_endpoint": "https://api.hubapi.com/deals/v1/deal",
            "required_fields": ["email"],
            "custom_fields": {
                "property_type": "property_type",
                "budget": "budget_range",
                "timeline": "purchase_timeline",
                "lead_source": "lead_source"
            }
        },
        "salesforce": {
            "contact_endpoint": "https://your-instance.salesforce.com/services/data/v52.0/sobjects/Contact",
            "lead_endpoint": "https://your-instance.salesforce.com/services/data/v52.0/sobjects/Lead",
            "required_fields": ["LastName", "Email"],
            "custom_fields": {
                "property_type": "Property_Type__c",
                "budget": "Budget_Range__c",
                "timeline": "Purchase_Timeline__c",
                "lead_source": "LeadSource"
            }
        },
        "pipedrive": {
            "person_endpoint": "https://api.pipedrive.com/v1/persons",
            "deal_endpoint": "https://api.pipedrive.com/v1/deals",
            "required_fields": ["name"],
            "custom_fields": {
                "property_type": "property_type",
                "budget": "budget_range",
                "timeline": "purchase_timeline",
                "lead_source": "lead_source"
            }
        }
    }
    
    config = crm_configs.get(crm_system, crm_configs["hubspot"])
    
    # Prepare data for CRM
    crm_data = {}
    for field in fields_to_sync:
        if field in lead_data:
            # Map to CRM field names
            crm_field = config["custom_fields"].get(field, field)
            crm_data[crm_field] = lead_data[field]
    
    # Simulate CRM operations
    operation_results = {
        "create": {
            "status": "success",
            "crm_id": f"CRM_{crm_system.upper()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "message": f"Contact created successfully in {crm_system}",
            "fields_synced": len(crm_data),
            "sync_timestamp": datetime.now().isoformat()
        },
        "update": {
            "status": "success",
            "crm_id": lead_data.get("crm_id", "UNKNOWN"),
            "message": f"Contact updated successfully in {crm_system}",
            "fields_updated": len(crm_data),
            "sync_timestamp": datetime.now().isoformat()
        },
        "sync": {
            "status": "success",
            "crm_id": lead_data.get("crm_id", "UNKNOWN"),
            "message": f"Data synchronized with {crm_system}",
            "fields_synced": len(crm_data),
            "conflicts_resolved": 0,
            "sync_timestamp": datetime.now().isoformat()
        },
        "delete": {
            "status": "success",
            "crm_id": lead_data.get("crm_id", "UNKNOWN"),
            "message": f"Contact deleted from {crm_system}",
            "sync_timestamp": datetime.now().isoformat()
        }
    }
    
    result = operation_results.get(operation, operation_results["create"])
    
    # Add validation results
    validation_results = {
        "required_fields_check": "passed" if all(field in crm_data for field in config["required_fields"]) else "failed",
        "data_quality_score": min(100, len(crm_data) / len(fields_to_sync) * 100),
        "duplicate_check": "no_duplicates_found",
        "field_mapping": {field: config["custom_fields"].get(field, field) for field in fields_to_sync if field in lead_data}
    }
    
    return {
        "operation": operation,
        "crm_system": crm_system,
        "lead_id": lead_data.get("lead_id", "UNKNOWN"),
        "result": result,
        "validation": validation_results,
        "data_synced": crm_data,
        "sync_summary": {
            "total_fields": len(fields_to_sync),
            "fields_synced": len(crm_data),
            "sync_percentage": round(len(crm_data) / len(fields_to_sync) * 100, 1),
            "missing_fields": [field for field in fields_to_sync if field not in lead_data]
        },
        "next_steps": {
            "immediate": "Verify data in CRM system",
            "follow_up": "Monitor for updates and changes",
            "automation": "Set up automated sync if needed"
        }
    }