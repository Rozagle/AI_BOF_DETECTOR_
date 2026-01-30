from pydantic import BaseModel
from typing import List, Optional

class VulnerabilityBase(BaseModel):
    type: str         
    severity: str     
    line: int
    description: str
    fix: str

class AnalysisResult(BaseModel):
    score: int
    vulnerabilities: List[VulnerabilityBase]
    summary: str