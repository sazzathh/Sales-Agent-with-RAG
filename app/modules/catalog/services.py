

from app.modules.catalog.repositories import ProductRepository
from app.modules.catalog.schemas import Page, ProductCreate,ProductRead,ProductFilters
from app.core.exceptions.errors import ConflictError,NotFoundError
from app.modules.catalog.models import Product

def to_read(product:Product)->ProductRead:
	return ProductRead.model_validate(obj=product)


class ProductService:
	"""Business Rules"""


	def __init__(self, repo: ProductRepository) -> None:
		self.repo: ProductRepository = repo

	async def create_product(self, data: ProductCreate) -> ProductRead:
		"""Create a new product in the catalog."""
		if await self.repo.exists_by_slug(data.slug):
			raise ConflictError(resource="Product", key = data.slug)
		product: Product = await self.repo.add(product=Product(**data.model_dump()))
		return to_read(product)

	async def get_product(self, slug:str)-> ProductRead :
		product:Product | None =await self.repo.get_by_slug(slug)
		if product is None:
			raise NotFoundError(resource="Product",key=slug)
		return to_read(product)

	async def get_all_products(self,filters:ProductFilters)-> Page:
		if(
			filters.min_price
			and filters.max_price
			and filters.min_price > filters.max_price
		):
			filters.min_price,filters.max_price = filters.max_price,filters.min_price
		items,total = await self.repo.search(f=filters)
		return Page(
			items=[to_read(product) for product in items],
			total=total,
			page=filters.page,
			page_size=filters.page_size
		)


	
	async def update_product(self, slug:str, data: ProductCreate) -> ProductRead:
		product:Product | None =await self.repo.get_by_slug(slug)
		if product is None:
			raise NotFoundError(resource="Product",key=slug)
		for field,value in data.model_dump(exclude_unset=True).items():
			setattr(product,field,value)
		await self.repo.save(product)
		return to_read(product)
	async def archive_product(self, slug:str) -> None:
		product:Product | None =await self.repo.get_by_slug(slug)
		if product is None:
			raise NotFoundError(resource="Product",key=slug)
		product.is_active = False
