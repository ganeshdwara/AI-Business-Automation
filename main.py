
from app.workflows.research_workflow import research_workflow


# User input
user_query = "What are the business opportunities in AI automation?"


# Execute seven-agent workflow
result = research_workflow.invoke({
    "query": user_query,
    "result": "",
    "analysis": "",
    "marketing_strategy": "",
    "financial_report": "",
    "operations_plan": "",
    "sales_strategy": "",
    "customer_support_plan": "",
    "final_report": ""
})


# Display all agent outputs
print("\n========== RESEARCH REPORT ==========\n")
print(result["result"])

print("\n========== BUSINESS ANALYSIS ==========\n")
print(result["analysis"])

print("\n========== MARKETING STRATEGY ==========\n")
print(result["marketing_strategy"])

print("\n========== FINANCIAL REPORT ==========\n")
print(result["financial_report"])

print("\n========== OPERATIONS PLAN ==========\n")
print(result["operations_plan"])

print("\n========== SALES STRATEGY ==========\n")
print(result["sales_strategy"])

print("\n========== CUSTOMER SUPPORT PLAN ==========\n")
print(result["customer_support_plan"])

print("\n========== FINAL BUSINESS REPORT ==========\n")
print(result["final_report"])
