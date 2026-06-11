from typing import Any, Dict, Optional

from crews.contentCreatorCrew import ContentCreatorCrew
from crews.marketAnalystCrew import MarketAnalystCrew
from utils.myLLM import init_llm


class MarketingFlow:
    def __init__(self, llm: Optional[Any] = None):
        self.llm = llm or init_llm()

    def kickoff(self, input_data: Dict[str, Any]) -> str:
        normalized_input = self._normalize_input(input_data)

        market_analysis = MarketAnalystCrew(self.llm).kickoff(normalized_input)
        normalized_input["market_analysis"] = market_analysis

        final_content = ContentCreatorCrew(self.llm).kickoff(normalized_input)
        return final_content

    def _normalize_input(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        customer_domain = str(input_data.get("customer_domain", "")).strip()
        project_description = str(input_data.get("project_description", "")).strip()
        supplemental_domains = input_data.get("supplemental_domains", [])

        if not customer_domain:
            raise ValueError("customer_domain is required")
        if not project_description:
            raise ValueError("project_description is required")

        if isinstance(supplemental_domains, str):
            supplemental_domains = supplemental_domains.replace(",", "\n").splitlines()

        supplemental_domains = [
            str(domain).strip()
            for domain in supplemental_domains
            if str(domain).strip()
        ]

        return {
            "customer_domain": customer_domain,
            "project_description": project_description,
            "supplemental_domains": "\n".join(
                f"- {domain}" for domain in supplemental_domains
            )
            or "无",
        }


testFlow = MarketingFlow
