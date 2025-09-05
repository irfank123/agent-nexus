from app.core.celery_app import celery_app
from app.services.sec_api import sec_api, format_cik
from app.crud import company as crud_company
from app.db.session import SessionLocal
from app.models.deal import Deal
from app.models.filing import Filing
from app.schemas.filing import FilingCreate
import logging
from dateutil.parser import parse

logger = logging.getLogger(__name__)

@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Checks for new filings every 15 minutes.
    sender.add_periodic_task(900.0, monitor_all_companies_filings.s(), name='monitor filings every 15 mins')

@celery_app.task(name="monitor_filings")
def monitor_all_companies_filings():
    """
    Monitor filings for all companies in active deals.
    """
    logger.info("Starting to monitor filings...")
    db = SessionLocal()

    companies = crud_company.get_multi(db, limit=1000)

    for company in companies:
        logger.info(f"Checking filings for {company.name} ({company.cik})")
        cik_formatted = format_cik(company.cik)
        try:
            submissions = sec_api.get_company_submissions(cik_formatted)
        except Exception as e:
            logger.error(f"Could not fetch submissions for CIK {cik_formatted}: {e}")
            continue

        if submissions:
            form_types_to_track = ["8-K", "10-Q", "DEF 14A", "S-4", "SC 13D", "SC 13G", "SC TO-T"]
            new_filings = sec_api.filter_filings(submissions, form_types_to_track)

            for filing_data in new_filings:
                existing_filing = db.query(Filing).filter(Filing.sec_accession_number == filing_data["sec_accession_number"]).first()
                if not existing_filing:
                    logger.info(f"New filing found for {company.name}: {filing_data['form_type']} {filing_data['sec_accession_number']}")

                    deal = db.query(Deal).filter((Deal.target_id == company.id) | (Deal.acquirer_id == company.id)).filter(Deal.status == 'announced').first()
                    if deal:
                        try:
                            filing_data['filing_date'] = parse(filing_data['filing_date'])
                            filing_data['report_date'] = parse(filing_data['report_date']) if filing_data['report_date'] else None

                            filing_in = FilingCreate(
                                deal_id=deal.id,
                                company_id=company.id,
                                **filing_data
                            )
                            db_filing = Filing(**filing_in.dict())
                            db.add(db_filing)
                            db.commit()

                            logger.info(f"Saved new filing {db_filing.id} to database.")
                            # process_filing_task.delay(db_filing.id) # for later
                        except Exception as e:
                            logger.error(f"Error processing or saving filing {filing_data['sec_accession_number']}: {e}")
                            db.rollback()

    db.close()
    logger.info("Finished monitoring filings.")
