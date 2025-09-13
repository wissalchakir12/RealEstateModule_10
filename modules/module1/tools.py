from agno.tools import tool
from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json


@tool(
    name="mls_integration",
    description="Access Multiple Listing Service data for property information and comparable sales",
    show_result=True,
)
def mls_integration(
    property_address: str,
    property_type: str = "residential",
    search_radius: float = 0.5,
    days_back: int = 365,
    min_sqft: Optional[int] = None,
    max_sqft: Optional[int] = None,
    min_bedrooms: Optional[int] = None,
    max_bedrooms: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Access MLS data for property information and comparable sales analysis.
    
    Args:
        property_address: Address of the subject property
        property_type: Type of property (residential/commercial/land)
        search_radius: Search radius in miles
        days_back: Number of days back to search for sales
        min_sqft: Minimum square footage filter
        max_sqft: Maximum square footage filter
        min_bedrooms: Minimum number of bedrooms
        max_bedrooms: Maximum number of bedrooms
        
    Returns:
        Dictionary containing MLS data and comparable sales
    """
    # Simulated MLS data - in production, this would connect to actual MLS API
    comparable_sales = [
        {
            "address": "123 Main St, Sample City, ST 12345",
            "sale_price": 450000,
            "sale_date": "2024-01-15",
            "sqft": 2200,
            "bedrooms": 3,
            "bathrooms": 2.5,
            "lot_size": 0.25,
            "year_built": 2010,
            "condition": "Good",
            "days_on_market": 45,
            "price_per_sqft": 204.55
        },
        {
            "address": "456 Oak Ave, Sample City, ST 12345",
            "sale_price": 485000,
            "sale_date": "2024-02-20",
            "sqft": 2400,
            "bedrooms": 4,
            "bathrooms": 3,
            "lot_size": 0.3,
            "year_built": 2015,
            "condition": "Excellent",
            "days_on_market": 28,
            "price_per_sqft": 202.08
        },
        {
            "address": "789 Pine Rd, Sample City, ST 12345",
            "sale_price": 420000,
            "sale_date": "2023-12-10",
            "sqft": 2000,
            "bedrooms": 3,
            "bathrooms": 2,
            "lot_size": 0.2,
            "year_built": 2008,
            "condition": "Fair",
            "days_on_market": 67,
            "price_per_sqft": 210.00
        }
    ]
    
    # Filter comparables based on criteria
    filtered_comps = []
    for comp in comparable_sales:
        if min_sqft and comp["sqft"] < min_sqft:
            continue
        if max_sqft and comp["sqft"] > max_sqft:
            continue
        if min_bedrooms and comp["bedrooms"] < min_bedrooms:
            continue
        if max_bedrooms and comp["bedrooms"] > max_bedrooms:
            continue
        filtered_comps.append(comp)
    
    # Calculate market statistics
    if filtered_comps:
        avg_price_per_sqft = sum(comp["price_per_sqft"] for comp in filtered_comps) / len(filtered_comps)
        avg_days_on_market = sum(comp["days_on_market"] for comp in filtered_comps) / len(filtered_comps)
        price_range = {
            "min": min(comp["sale_price"] for comp in filtered_comps),
            "max": max(comp["sale_price"] for comp in filtered_comps),
            "median": sorted([comp["sale_price"] for comp in filtered_comps])[len(filtered_comps)//2]
        }
    else:
        avg_price_per_sqft = 0
        avg_days_on_market = 0
        price_range = {"min": 0, "max": 0, "median": 0}
    
    return {
        "subject_property": {
            "address": property_address,
            "property_type": property_type,
            "search_criteria": {
                "radius_miles": search_radius,
                "days_back": days_back,
                "sqft_range": [min_sqft, max_sqft],
                "bedroom_range": [min_bedrooms, max_bedrooms]
            }
        },
        "comparable_sales": filtered_comps,
        "market_statistics": {
            "total_comparables": len(filtered_comps),
            "average_price_per_sqft": round(avg_price_per_sqft, 2),
            "average_days_on_market": round(avg_days_on_market, 1),
            "price_range": price_range
        },
        "analysis_date": datetime.now().isoformat()
    }


@tool(
    name="avm_engine",
    description="Automated Valuation Model for property pricing using multiple methodologies",
    show_result=True,
)
def avm_engine(
    property_address: str,
    property_sqft: int,
    bedrooms: int,
    bathrooms: float,
    lot_size: float,
    year_built: int,
    condition: str,
    comparable_sales: List[Dict[str, Any]],
    market_trend: float = 0.02,
) -> Dict[str, Any]:
    """
    Automated Valuation Model for property pricing using multiple methodologies.
    
    Args:
        property_address: Address of the subject property
        property_sqft: Square footage of the property
        bedrooms: Number of bedrooms
        bathrooms: Number of bathrooms
        lot_size: Lot size in acres
        year_built: Year the property was built
        condition: Property condition (Excellent/Good/Fair/Poor)
        comparable_sales: List of comparable sales data
        market_trend: Market appreciation rate (decimal)
        
    Returns:
        Dictionary containing AVM valuation results
    """
    if not comparable_sales:
        return {"error": "No comparable sales data provided"}
    
    # Extract comparable data with error handling
    try:
        comp_prices = [comp.get("sale_price", 0) for comp in comparable_sales]
        comp_sqft = [comp.get("sqft", 0) for comp in comparable_sales]
        
        # Handle sale dates with different formats
        comp_dates = []
        for comp in comparable_sales:
            sale_date = comp.get("sale_date")
            if sale_date:
                try:
                    if isinstance(sale_date, str):
                        comp_dates.append(datetime.strptime(sale_date, "%Y-%m-%d"))
                    else:
                        comp_dates.append(sale_date)
                except ValueError:
                    # Try alternative date format
                    try:
                        comp_dates.append(datetime.strptime(sale_date, "%m/%d/%Y"))
                    except ValueError:
                        comp_dates.append(datetime.now())  # Default to current date
            else:
                comp_dates.append(datetime.now())  # Default to current date
        
        # Method 1: Price per Square Foot
        price_per_sqft_values = []
        for comp in comparable_sales:
            if comp.get("price_per_sqft"):
                price_per_sqft_values.append(comp["price_per_sqft"])
            elif comp.get("sale_price") and comp.get("sqft"):
                price_per_sqft_values.append(comp["sale_price"] / comp["sqft"])
        
        if not price_per_sqft_values:
            return {"error": "No valid price per square foot data available"}
            
        avg_price_per_sqft = sum(price_per_sqft_values) / len(price_per_sqft_values)
        
    except Exception as e:
        return {"error": f"Error processing comparable sales data: {str(e)}"}
    
    # Adjust for condition
    condition_multipliers = {
        "Excellent": 1.1,
        "Good": 1.0,
        "Fair": 0.9,
        "Poor": 0.8
    }
    condition_adj = condition_multipliers.get(condition, 1.0)
    
    # Adjust for age
    current_year = datetime.now().year
    age = current_year - year_built
    age_adj = max(0.85, 1.0 - (age * 0.005))  # 0.5% depreciation per year, minimum 85%
    
    # Adjust for market trend with error handling
    if comp_dates:
        days_since_sale = [(datetime.now() - date).days for date in comp_dates]
        avg_days_since_sale = sum(days_since_sale) / len(days_since_sale)
        market_adj = (1 + market_trend) ** (avg_days_since_sale / 365)
    else:
        market_adj = 1.0  # No adjustment if no date data
    
    # Calculate price per sqft valuation
    price_per_sqft_valuation = property_sqft * avg_price_per_sqft * condition_adj * age_adj * market_adj
    
    # Method 2: Regression Analysis (simplified)
    # Create features matrix with error handling
    features = []
    for comp in comparable_sales:
        features.append([
            comp.get("sqft", 0),
            comp.get("bedrooms", 0),
            comp.get("bathrooms", 0),
            comp.get("lot_size", 0),
            current_year - comp.get("year_built", current_year)
        ])
    
    # Simple linear regression coefficients (in production, use sklearn)
    coefficients = [150, 5000, 10000, 20000, -500]  # [sqft, bedrooms, bathrooms, lot_size, age]
    intercept = 50000
    
    # Calculate regression valuation
    subject_features = [property_sqft, bedrooms, bathrooms, lot_size, age]
    regression_valuation = intercept + sum(coef * feature for coef, feature in zip(coefficients, subject_features))
    
    # Method 3: Comparable Sales Adjustment
    adjusted_comps = []
    for comp in comparable_sales:
        # Adjust for differences with error handling
        comp_sqft = comp.get("sqft", 0)
        comp_bedrooms = comp.get("bedrooms", 0)
        comp_bathrooms = comp.get("bathrooms", 0)
        comp_lot_size = comp.get("lot_size", 0)
        comp_year_built = comp.get("year_built", current_year)
        comp_sale_price = comp.get("sale_price", 0)
        
        sqft_diff = (property_sqft - comp_sqft) * avg_price_per_sqft
        bedroom_diff = (bedrooms - comp_bedrooms) * 5000
        bathroom_diff = (bathrooms - comp_bathrooms) * 10000
        lot_diff = (lot_size - comp_lot_size) * 20000
        age_diff = (age - (current_year - comp_year_built)) * -500
        
        adjusted_price = comp_sale_price + sqft_diff + bedroom_diff + bathroom_diff + lot_diff + age_diff
        adjusted_comps.append(adjusted_price)
    
    # Calculate adjusted sales valuation with error handling
    if adjusted_comps:
        adjusted_sales_valuation = sum(adjusted_comps) / len(adjusted_comps)
    else:
        adjusted_sales_valuation = price_per_sqft_valuation  # Fallback to price per sqft
    
    # Final valuation (weighted average)
    final_valuation = (
        price_per_sqft_valuation * 0.4 +
        regression_valuation * 0.3 +
        adjusted_sales_valuation * 0.3
    )
    
    # Confidence score based on data quality
    confidence_factors = []
    if len(comparable_sales) >= 3:
        confidence_factors.append(0.3)
    if avg_days_since_sale < 180:
        confidence_factors.append(0.2)
    if len([comp for comp in comparable_sales if abs(comp["sqft"] - property_sqft) / property_sqft < 0.2]) >= 2:
        confidence_factors.append(0.3)
    if len([comp for comp in comparable_sales if comp["bedrooms"] == bedrooms]) >= 1:
        confidence_factors.append(0.2)
    
    confidence_score = sum(confidence_factors)
    
    return {
        "subject_property": {
            "address": property_address,
            "sqft": property_sqft,
            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "lot_size": lot_size,
            "year_built": year_built,
            "condition": condition
        },
        "valuation_methods": {
            "price_per_sqft": {
                "value": round(price_per_sqft_valuation, 2),
                "price_per_sqft": round(avg_price_per_sqft, 2),
                "adjustments": {
                    "condition": condition_adj,
                    "age": age_adj,
                    "market_trend": market_adj
                }
            },
            "regression_analysis": {
                "value": round(regression_valuation, 2),
                "coefficients": coefficients,
                "intercept": intercept
            },
            "adjusted_comparables": {
                "value": round(adjusted_sales_valuation, 2),
                "adjusted_prices": [round(price, 2) for price in adjusted_comps]
            }
        },
        "final_valuation": {
            "value": round(final_valuation, 2),
            "confidence_score": round(confidence_score, 2),
            "valuation_date": datetime.now().isoformat(),
            "methodology": "Weighted average of three methods"
        },
        "market_conditions": {
            "trend": market_trend,
            "avg_days_since_sale": round(avg_days_since_sale, 1),
            "comparable_count": len(comparable_sales)
        }
    }


@tool(
    name="market_trend_analyzer",
    description="Analyze market trends and seasonal patterns for property valuation",
    show_result=True,
)
def market_trend_analyzer(
    location: str,
    property_type: str = "residential",
    analysis_period: int = 24,
    include_seasonal: bool = True,
) -> Dict[str, Any]:
    """
    Analyze market trends and seasonal patterns for property valuation.
    
    Args:
        location: Geographic location (city, state, zip code)
        property_type: Type of property (residential/commercial/land)
        analysis_period: Analysis period in months
        include_seasonal: Whether to include seasonal analysis
        
    Returns:
        Dictionary containing market trend analysis
    """
    # Simulated market data - in production, this would connect to market data APIs
    months_back = analysis_period
    current_date = datetime.now()
    
    # Generate simulated price data
    base_price = 400000
    price_data = []
    seasonal_factors = [0.95, 0.92, 0.98, 1.05, 1.08, 1.10, 1.12, 1.08, 1.05, 1.02, 0.98, 0.95]  # Monthly seasonal factors
    
    for i in range(months_back):
        month_date = current_date - timedelta(days=30 * i)
        month = month_date.month - 1
        
        # Base trend (2% annual appreciation)
        trend_factor = (1.02) ** (i / 12)
        
        # Seasonal factor
        seasonal_factor = seasonal_factors[month] if include_seasonal else 1.0
        
        # Random variation
        random_factor = np.random.normal(1.0, 0.02)
        
        price = base_price * trend_factor * seasonal_factor * random_factor
        
        price_data.append({
            "date": month_date.strftime("%Y-%m"),
            "price": round(price, 2),
            "price_index": round((price / base_price) * 100, 2)
        })
    
    # Calculate trends
    prices = [data["price"] for data in price_data]
    price_indices = [data["price_index"] for data in price_data]
    
    # Linear regression for trend
    x = np.arange(len(prices))
    y = np.array(prices)
    slope, intercept = np.polyfit(x, y, 1)
    
    # Calculate growth rates
    monthly_growth = slope / np.mean(prices)
    annual_growth = monthly_growth * 12
    
    # Volatility calculation
    returns = [(prices[i] - prices[i-1]) / prices[i-1] for i in range(1, len(prices))]
    volatility = np.std(returns) * np.sqrt(12)  # Annualized volatility
    
    # Seasonal analysis
    seasonal_analysis = {}
    if include_seasonal:
        monthly_avg = {}
        for data in price_data:
            month = datetime.strptime(data["date"], "%Y-%m").month
            if month not in monthly_avg:
                monthly_avg[month] = []
            monthly_avg[month].append(data["price_index"])
        
        for month, indices in monthly_avg.items():
            seasonal_analysis[month] = {
                "month_name": datetime(2024, month, 1).strftime("%B"),
                "avg_index": round(np.mean(indices), 2),
                "volatility": round(np.std(indices), 2)
            }
    
    # Market cycle analysis
    cycle_phase = "Expansion" if annual_growth > 0.03 else "Stable" if annual_growth > 0 else "Contraction"
    
    return {
        "location": location,
        "property_type": property_type,
        "analysis_period": f"{analysis_period} months",
        "analysis_date": current_date.isoformat(),
        "price_trend": {
            "slope": round(slope, 2),
            "intercept": round(intercept, 2),
            "monthly_growth_rate": round(monthly_growth * 100, 3),
            "annual_growth_rate": round(annual_growth * 100, 2),
            "volatility": round(volatility * 100, 2)
        },
        "market_cycle": {
            "phase": cycle_phase,
            "growth_rate": round(annual_growth * 100, 2),
            "volatility_level": "High" if volatility > 0.15 else "Medium" if volatility > 0.10 else "Low"
        },
        "price_data": price_data[-12:],  # Last 12 months
        "seasonal_analysis": seasonal_analysis,
        "forecast": {
            "next_3_months": round(prices[-1] * (1 + monthly_growth * 3), 2),
            "next_6_months": round(prices[-1] * (1 + monthly_growth * 6), 2),
            "next_12_months": round(prices[-1] * (1 + annual_growth), 2)
        }
    }


@tool(
    name="market_monitor",
    description="Monitor real-time market developments and risk signals",
    show_result=True,
)
def market_monitor(
    location: str,
    monitor_types: List[str] = ["economic", "development", "regulatory"],
    alert_threshold: float = 0.05,
) -> Dict[str, Any]:
    """
    Monitor real-time market developments and risk signals.
    
    Args:
        location: Geographic location to monitor
        monitor_types: Types of monitoring (economic, development, regulatory, demographic)
        alert_threshold: Threshold for generating alerts (5% change)
        
    Returns:
        Dictionary containing market monitoring results and alerts
    """
    current_date = datetime.now()
    
    # Simulated monitoring data
    monitoring_results = {
        "economic": {
            "unemployment_rate": 3.8,
            "gdp_growth": 2.1,
            "inflation_rate": 2.5,
            "interest_rates": 5.25,
            "consumer_confidence": 108.5,
            "status": "Stable",
            "alerts": []
        },
        "development": {
            "new_construction_permits": 45,
            "commercial_development": 3,
            "infrastructure_projects": 2,
            "zoning_changes": 1,
            "status": "Active",
            "alerts": [
                {
                    "type": "New Development",
                    "description": "New shopping center approved in downtown area",
                    "impact": "Positive",
                    "date": "2024-01-15"
                }
            ]
        },
        "regulatory": {
            "property_tax_changes": 0.0,
            "zoning_updates": 1,
            "building_code_changes": 0,
            "environmental_regulations": 0,
            "status": "Stable",
            "alerts": []
        },
        "demographic": {
            "population_growth": 1.2,
            "median_income_change": 3.5,
            "age_demographics": "Aging",
            "migration_patterns": "Inbound",
            "status": "Growing",
            "alerts": []
        }
    }
    
    # Risk assessment
    risk_factors = []
    risk_score = 0
    
    # Economic risks
    if monitoring_results["economic"]["unemployment_rate"] > 5.0:
        risk_factors.append("High unemployment rate")
        risk_score += 0.3
    if monitoring_results["economic"]["interest_rates"] > 6.0:
        risk_factors.append("High interest rates")
        risk_score += 0.2
    
    # Development risks
    if monitoring_results["development"]["new_construction_permits"] > 50:
        risk_factors.append("High construction activity - potential oversupply")
        risk_score += 0.2
    
    # Regulatory risks
    if monitoring_results["regulatory"]["property_tax_changes"] > 0.05:
        risk_factors.append("Significant property tax increase")
        risk_score += 0.3
    
    # Market signals
    market_signals = {
        "inventory_levels": "Low",  # Low/Medium/High
        "days_on_market": 28,
        "price_reductions": 15,
        "new_listings": 120,
        "pending_sales": 95,
        "absorption_rate": 0.79  # Pending/New listings
    }
    
    # Generate alerts based on threshold
    alerts = []
    for monitor_type in monitor_types:
        if monitor_type in monitoring_results:
            for alert in monitoring_results[monitor_type].get("alerts", []):
                alerts.append({
                    "category": monitor_type.title(),
                    "type": alert["type"],
                    "description": alert["description"],
                    "impact": alert["impact"],
                    "date": alert["date"],
                    "severity": "High" if alert["impact"] == "Negative" else "Medium"
                })
    
    # Overall market health
    health_score = 100 - (risk_score * 100)
    if health_score >= 80:
        health_status = "Excellent"
    elif health_score >= 60:
        health_status = "Good"
    elif health_score >= 40:
        health_status = "Fair"
    else:
        health_status = "Poor"
    
    return {
        "location": location,
        "monitoring_date": current_date.isoformat(),
        "monitored_categories": monitor_types,
        "monitoring_results": {k: v for k, v in monitoring_results.items() if k in monitor_types},
        "risk_assessment": {
            "risk_score": round(risk_score, 2),
            "risk_factors": risk_factors,
            "overall_risk": "Low" if risk_score < 0.3 else "Medium" if risk_score < 0.6 else "High"
        },
        "market_signals": market_signals,
        "alerts": alerts,
        "market_health": {
            "score": round(health_score, 1),
            "status": health_status,
            "recommendation": "Monitor closely" if health_score < 60 else "Continue monitoring"
        }
    }


@tool(
    name="comps_analyzer",
    description="Analyze comparable sales and generate adjustment factors",
    show_result=True,
)
def comps_analyzer(
    subject_property: Dict[str, Any],
    comparable_sales: List[Dict[str, Any]],
    adjustment_factors: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    """
    Analyze comparable sales and generate adjustment factors for property valuation.
    
    Args:
        subject_property: Subject property characteristics
        comparable_sales: List of comparable sales data
        adjustment_factors: Custom adjustment factors (optional)
        
    Returns:
        Dictionary containing comparable sales analysis and adjustments
    """
    if not comparable_sales:
        return {"error": "No comparable sales provided"}
    
    # Default adjustment factors
    default_factors = {
        "sqft": 150,  # per sqft
        "bedroom": 5000,  # per bedroom
        "bathroom": 10000,  # per bathroom
        "lot_size": 20000,  # per acre
        "age": -500,  # per year
        "condition": {"Excellent": 0.1, "Good": 0.0, "Fair": -0.1, "Poor": -0.2},
        "garage": 5000,  # per garage space
        "pool": 15000,  # pool presence
        "view": 10000,  # view premium
    }
    
    factors = adjustment_factors or default_factors
    
    # Analyze each comparable
    analyzed_comps = []
    for comp in comparable_sales:
        # Calculate adjustments
        adjustments = {}
        total_adjustment = 0
        
        # Square footage adjustment
        if "sqft" in subject_property and "sqft" in comp:
            sqft_diff = subject_property["sqft"] - comp["sqft"]
            sqft_factor = factors.get("sqft", 150)  # Fallback to 150
            sqft_adj = sqft_diff * sqft_factor
            adjustments["sqft"] = sqft_adj
            total_adjustment += sqft_adj
        
        # Bedroom adjustment
        if "bedrooms" in subject_property and "bedrooms" in comp:
            bedroom_diff = subject_property["bedrooms"] - comp["bedrooms"]
            bedroom_factor = factors.get("bedroom", factors.get("bedrooms", 5000))  # Fallback to 5000
            bedroom_adj = bedroom_diff * bedroom_factor
            adjustments["bedrooms"] = bedroom_adj
            total_adjustment += bedroom_adj
        
        # Bathroom adjustment
        if "bathrooms" in subject_property and "bathrooms" in comp:
            bathroom_diff = subject_property["bathrooms"] - comp["bathrooms"]
            bathroom_factor = factors.get("bathroom", 10000)  # Fallback to 10000
            bathroom_adj = bathroom_diff * bathroom_factor
            adjustments["bathrooms"] = bathroom_adj
            total_adjustment += bathroom_adj
        
        # Lot size adjustment
        if "lot_size" in subject_property and "lot_size" in comp:
            lot_diff = subject_property["lot_size"] - comp["lot_size"]
            lot_factor = factors.get("lot_size", 20000)  # Fallback to 20000
            lot_adj = lot_diff * lot_factor
            adjustments["lot_size"] = lot_adj
            total_adjustment += lot_adj
        
        # Age adjustment
        if "year_built" in subject_property and "year_built" in comp:
            current_year = datetime.now().year
            subject_age = current_year - subject_property["year_built"]
            comp_age = current_year - comp["year_built"]
            age_diff = subject_age - comp_age
            age_factor = factors.get("age", -500)  # Fallback to -500
            age_adj = age_diff * age_factor
            adjustments["age"] = age_adj
            total_adjustment += age_adj
        
        # Condition adjustment
        if "condition" in subject_property and "condition" in comp:
            subject_cond = subject_property["condition"]
            comp_cond = comp["condition"]
            condition_factors = factors.get("condition", {"Excellent": 0.1, "Good": 0.0, "Fair": -0.1, "Poor": -0.2})
            if subject_cond in condition_factors and comp_cond in condition_factors:
                cond_adj = (condition_factors[subject_cond] - condition_factors[comp_cond]) * comp.get("sale_price", 0)
                adjustments["condition"] = cond_adj
                total_adjustment += cond_adj
        
        # Calculate adjusted sale price
        sale_price = comp.get("sale_price", 0)
        adjusted_price = sale_price + total_adjustment
        
        analyzed_comp = {
            "original_data": comp,
            "adjustments": adjustments,
            "total_adjustment": round(total_adjustment, 2),
            "adjusted_sale_price": round(adjusted_price, 2),
            "adjustment_percentage": round((total_adjustment / comp["sale_price"]) * 100, 2)
        }
        
        analyzed_comps.append(analyzed_comp)
    
    # Calculate final valuation
    adjusted_prices = [comp["adjusted_sale_price"] for comp in analyzed_comps]
    final_valuation = sum(adjusted_prices) / len(adjusted_prices)
    
    # Calculate confidence metrics
    price_variance = np.var(adjusted_prices)
    price_std = np.std(adjusted_prices)
    coefficient_of_variation = price_std / final_valuation
    
    # Quality assessment
    quality_factors = []
    if len(comparable_sales) >= 3:
        quality_factors.append("Sufficient comparables")
    if coefficient_of_variation < 0.1:
        quality_factors.append("Low price variance")
    if all(abs(comp["adjustment_percentage"]) < 20 for comp in analyzed_comps):
        quality_factors.append("Reasonable adjustments")
    
    confidence_score = len(quality_factors) / 3
    
    return {
        "subject_property": subject_property,
        "adjustment_factors": factors,
        "analyzed_comparables": analyzed_comps,
        "valuation_summary": {
            "final_valuation": round(final_valuation, 2),
            "price_range": {
                "min": round(min(adjusted_prices), 2),
                "max": round(max(adjusted_prices), 2),
                "median": round(np.median(adjusted_prices), 2)
            },
            "statistics": {
                "mean": round(np.mean(adjusted_prices), 2),
                "std_deviation": round(price_std, 2),
                "coefficient_of_variation": round(coefficient_of_variation, 3)
            }
        },
        "quality_assessment": {
            "confidence_score": round(confidence_score, 2),
            "quality_factors": quality_factors,
            "recommendation": "High confidence" if confidence_score > 0.7 else "Medium confidence" if confidence_score > 0.4 else "Low confidence"
        },
        "analysis_date": datetime.now().isoformat()
    }
