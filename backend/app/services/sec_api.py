import httpx
from tenacity import retry, stop_after_attempt, wait_exponential
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

def format_cik(cik: int | str) -> str:
    """Format CIK to 10-digit string with leading zeros."""
    return str(cik).zfill(10)

class SEC_API:
    def __init__(self):
        self.base_url = "https://data.sec.gov"
        self.headers = {"User-Agent": settings.SEC_USER_AGENT}

    @retry(wait=wait_exponential(multiplier=1, min=4, max=10), stop=stop_after_attempt(5))
    def get_company_submissions(self, cik: str) -> dict | None:
        """
        Get all submissions for a given CIK.
        The CIK must be 10 digits, zero-padded.
        """
        url = f"{self.base_url}/submissions/CIK{cik}.json"
        with httpx.Client() as client:
            try:
                response = client.get(url, headers=self.headers)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error for CIK {cik}: {e}")
                if e.response.status_code == 404:
                    return None
                raise
            except httpx.RequestError as e:
                logger.error(f"Request error for CIK {cik}: {e}")
                raise
        return None

    def filter_filings(self, submissions: dict, form_types: list[str]) -> list[dict]:
        """
        Filter filings from the submissions JSON based on form type.
        """
        recent_filings = submissions.get("filings", {}).get("recent", {})
        filtered = []

        if not recent_filings:
            return []

        filing_dates = recent_filings.get("filingDate", [])
        form_types_list = recent_filings.get("form", [])
        accession_numbers = recent_filings.get("accessionNumber", [])
        report_dates = recent_filings.get("reportDate", [])
        primary_documents = recent_filings.get("primaryDocument", [])

        num_filings = len(filing_dates)

        for i in range(num_filings):
            form_type = form_types_list[i]
            if form_type in form_types:
                accession_number_cleaned = accession_numbers[i].replace("-", "")
                primary_document = primary_documents[i]
                url = f"https://www.sec.gov/Archives/edgar/data/{submissions['cik']}/{accession_number_cleaned}/{primary_document}"

                filtered.append({
                    "form_type": form_type,
                    "sec_accession_number": accession_numbers[i],
                    "filing_date": filing_dates[i],
                    "report_date": report_dates[i],
                    "url": url,
                })

        return filtered


sec_api = SEC_API()
