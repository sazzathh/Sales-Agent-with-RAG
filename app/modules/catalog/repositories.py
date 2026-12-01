from typing import Any, Sequence

from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.catalog.models import Product
from sqlalchemy import UUID, func, or_, select
from sqlalchemy.sql import Select

from app.modules.catalog.schemas import ProductFilters, SortOption

SORTS: dict[SortOption, Any] = {
	SortOption.NEWEST: Product.created_at.desc(),
	SortOption.PRICE_ASC: Product.price.asc(),
	SortOption.PRICE_DESC: Product.price.desc(),
	SortOption.NAME: Product.name.asc(),
}

class ProductRepository:
	"""All sql for product lives here"""
	def __init__(self, session: AsyncSession)-> None:
		self.db_session: AsyncSession = session

	async def add(self, product: Product) -> None:
		"""Add a new product to the database."""
		self.db_session.add(instance=product)	
		return await self.save(product)

	async def save(self, product: Product) -> Product:
		await self.db_session.flush()
		await self.db_session.refresh(instance=product)
		return product

	async def get_by_slug(self, slug: str)-> Product | None:
		"""Retrieve a product by its slug."""
		stmt: Select[tuple[Product]] = select(Product).where(Product.slug == slug,
			Product.is_active.is_(other=True)
		)
		return await self.db_session.scalar(stmt)

	async def exists_by_slug(self, slug: str) -> bool:
		"""Check if a product with the given slug exists."""
		stmt: Select[tuple[UUID]] = select(Product.id).where(
			Product.slug == slug,Product.is_active.is_(other=True)
		)
		return await self.db_session.scalar(stmt) is not None

	def _filtered(self, f:ProductFilters)->Select:
		stmt:Select[tuple[Product]] = select(Product).where(Product.is_active.is_(other=True)) 
		if f.q:
			pattern:str = f"%{f.q}%"
			stmt:Select[tuple[Product]] = stmt.where(
				or_(
					Product.name.ilike(other=pattern),
					Product.description.ilike(other=pattern),
					Product.brand.ilike(other=pattern),
				)
			)
		if f.category:
			stmt:Select[tuple[Product]] = stmt.where(Product.category == f.category)
		if f.brand:
			stmt:Select[tuple[Product]] = stmt.where(func.lower(Product.brand) == f.brand.lower())
		if f.min_price is not None:
			stmt:Select[tuple[Product]] = stmt.where(Product.price >= f.min_price)
		if f.max_price is not None:
			stmt:Select[tuple[Product]] = stmt.where(Product.price <= f.max_price)
		if f.in_stock is True:
			stmt:Select[tuple[Product]] = stmt.where(Product.stock > 0)
		if f.in_stock is False:
			stmt:Select[tuple[Product]] = stmt.where(Product.stock == 0)
		return stmt

	async def search(self, f: ProductFilters)->tuple[list[Product], int]:
		"""Search for products based on filters and return a list of products and total count."""
		base:Any = self._filtered(f=f)
		total:int | None = await self.db_session.scalar(
			select(func.count()).select_from(base.subquery())
		)
		stmt: Select[Any] =(
			base.order_by(SORTS[f.sort],Product.id)
			.offset((f.page - 1) * f.page_size)
			.limit(f.page_size)
		) 
		items:Sequence[Any] = (await self.db_session.scalars(stmt)).all()
		return list(items), total or 0
								
