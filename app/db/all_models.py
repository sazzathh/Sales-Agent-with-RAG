"""import all models here so that Base has them before being imported by Alembic"""

from app.modules.users.models import User
from app.modules.catalog.models import Product
from app.modules.knowledge.models import KnowledgeChunk

