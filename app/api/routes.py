
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.workflows.research_workflow import research_workflow

router = APIRouter()


class BusinessRequest(BaseModel):
    query: str


@router.post("/run-business-analysis")
def run_business_analysis(request: BusinessRequest):

    try:
        initial_state = {
            "query": request.query,
            "result": "",
            "analysis": "",
            "marketing_strategy": "",
            "financial_report": "",
            "operations_plan": "",
            "sales_strategy": "",
            "customer_support_plan": "",
            "final_report": ""
        }

        result = research_workflow.invoke(initial_state)

        return result

    except Exception as error:

        error_message = str(error)

        if "503" in error_message or "429" in error_message:
            raise HTTPException(
                status_code=503,
                detail="Gemini is temporarily unavailable. Please try again shortly."
            )

        raise HTTPException(
            status_code=500,
            detail="Business analysis failed. Check server logs."
        )
