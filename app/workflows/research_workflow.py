
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from app.agents.research_agent import ResearchAgent
from app.agents.business_analyst_agent import BusinessAnalystAgent
from app.agents.marketing_strategist_agent import MarketingStrategistAgent
from app.agents.finance_analyst_agent import FinanceAnalystAgent
from app.agents.operations_manager_agent import OperationsManagerAgent
from app.agents.sales_strategy_agent import SalesStrategyAgent
from app.agents.customer_support_agent import CustomerSupportAgent
from app.agents.business_report_agent import BusinessReportAgent


# 1. Define shared workflow state
class ResearchState(TypedDict):
    query: str
    result: str
    analysis: str
    marketing_strategy: str
    financial_report: str
    operations_plan: str
    sales_strategy: str
    customer_support_plan: str
    final_report: str


# 2. Create agents
research_agent = ResearchAgent()
business_analyst = BusinessAnalystAgent()
marketing_strategist = MarketingStrategistAgent()
finance_analyst = FinanceAnalystAgent()
operations_manager = OperationsManagerAgent()
sales_strategist = SalesStrategyAgent()
customer_support = CustomerSupportAgent()
business_report = BusinessReportAgent()


# 3. Research node
def research_node(state: ResearchState):
    response = research_agent.research(state["query"])
    return {"result": response}


# 4. Business analysis node
def business_analysis_node(state: ResearchState):
    response = business_analyst.analyse(state["result"])
    return {"analysis": response}


# 5. Marketing strategy node
def marketing_strategy_node(state: ResearchState):
    response = marketing_strategist.create_strategy(
        state["analysis"]
    )
    return {"marketing_strategy": response}


# 6. Finance analysis node
def finance_analysis_node(state: ResearchState):
    response = finance_analyst.analyse_finances(
        state["analysis"],
        state["marketing_strategy"]
    )
    return {"financial_report": response}


# 7. Operations management node
def operations_management_node(state: ResearchState):
    response = operations_manager.create_operations_plan(
        state["analysis"],
        state["marketing_strategy"],
        state["financial_report"]
    )
    return {"operations_plan": response}


# 8. Sales strategy node
def sales_strategy_node(state: ResearchState):
    response = sales_strategist.create_sales_strategy(
        state["analysis"],
        state["marketing_strategy"],
        state["financial_report"]
    )
    return {"sales_strategy": response}


# 9. Customer support node
def customer_support_node(state: ResearchState):
    response = customer_support.handle_customer_queries(
        state["analysis"]
    )
    return {"customer_support_plan": response}


# 10. Business report node
def business_report_node(state: ResearchState):

    response = business_report.generate_report(
        state["result"],
        state["analysis"],
        state["marketing_strategy"],
        state["financial_report"],
        state["operations_plan"],
        state["sales_strategy"],
        state["customer_support_plan"]
    )

    return {"final_report": response}


# 11. Build workflow
builder = StateGraph(ResearchState)

builder.add_node("research", research_node)
builder.add_node("business_analysis", business_analysis_node)
builder.add_node("marketing_strategy", marketing_strategy_node)
builder.add_node("finance_analysis", finance_analysis_node)
builder.add_node("operations_management", operations_management_node)
builder.add_node("sales_strategy", sales_strategy_node)
builder.add_node("customer_support", customer_support_node)
builder.add_node("business_report", business_report_node)



# 12. Connect nodes

builder.add_edge(START, "research")
builder.add_edge("research", "business_analysis")
builder.add_edge("business_analysis", "marketing_strategy")
builder.add_edge("marketing_strategy", "finance_analysis")

# Run three independent agents in parallel
builder.add_edge("finance_analysis", "operations_management")
builder.add_edge("finance_analysis", "sales_strategy")
builder.add_edge("finance_analysis", "customer_support")

# Wait for all three agents to finish
builder.add_edge(
    ["operations_management", "sales_strategy", "customer_support"],
    "business_report"
)

builder.add_edge("business_report", END)

# 13. Compile workflow
research_workflow = builder.compile()
