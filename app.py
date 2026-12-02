from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date
from typing import List, Dict
import random

app = FastAPI(title="MortgageRateBot API", version="0.1.0")


@app.get("/health")
def health_check() -> Dict[str, str]:
    """Simple health check."""
    return {"status": "ok"}


class RateInfo(BaseModel):
    """Mortgage rate details for a specific product."""
    product: str = Field(..., example="30-year Fixed")
    rate: float = Field(..., example=3.75)
    apr: float = Field(..., example=3.90)
    last_updated: date = Field(..., example="2024-01-01")


class RatesResponse(BaseModel):
    """Response model for the demo rates endpoint."""
    date: date = Field(..., example="2024-01-01")
    rates: List[RateInfo]


def _generate_mock_rates() -> List[RateInfo]:
    """Create a small set of realistic mock mortgage rates."""
    products = [
        "15-year Fixed",
        "30-year Fixed",
        "5/1 ARM",
        "7/1 ARM",
        "Jumbo 30-year Fixed",
    ]
    today = date.today()
    rates = []
    for prod in products:
        base = 2.5 if "15-year" in prod else 3.0
        spread = random.uniform(0, 1.5)
        rate = round(base + spread, 2)
        apr = round(rate + random.uniform(0.1, 0.3), 2)
        rates.append(RateInfo(product=prod, rate=rate, apr=apr, last_updated=today))
    return rates


@app.get("/rates", response_model=RatesResponse)
def get_mortgage_rates() -> RatesResponse:
    """
    Demo endpoint that returns the day's mortgage rates.
    In a real implementation this would call external data sources
    and apply AI logic to generate custom reports.
    """
    try:
        rates = _generate_mock_rates()
        return RatesResponse(date=date.today(), rates=rates)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
