# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base  # noqa
from app.models.company import Company  # noqa
from app.models.deal import Deal  # noqa
from app.models.filing import Filing  # noqa
