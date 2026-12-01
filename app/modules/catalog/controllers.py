

from typing import Annotated

from fastapi import APIRouter, Query, status,Depends

from app.modules.catalog.schemas import Page, ProductCreate, ProductFilters, ProductRead, ProductUpdate
from app.modules.catalog.dependencies import ProductServiceDep
from app.modules.users.dependencies import require_admin

router:APIRouter = APIRouter(prefix="/products",tags=["Products"])

@router.get(path="", response_model=Page)
async def list_products(filters: Annotated[ProductFilters, Query()],
    						service: ProductServiceDep) -> Page:
	"""Get all products from the catalog with optional filters."""
	return await service.get_all_products(filters)

@router.get(path="/{slug}", response_model = ProductRead)
async def get_product(slug:str, service: ProductServiceDep) -> ProductRead:
	"""Get a product by its slug."""
	return await service.get_product(slug)

@router.post(path="", response_model=ProductRead,dependencies=[Depends(require_admin)])
async def create_product(data: ProductCreate, service: ProductServiceDep)-> ProductRead:
	"""Create a new product in the catalog."""
	return await service.create_product(data=data)

@router.patch(path="/{slug}", response_model=ProductRead)
async def update_product(slug:str,
                         	data: ProductUpdate,service: ProductServiceDep) -> ProductRead:
	"""Update an existing product in the catalog."""
	return await service.update_product(slug,data)

@router.delete(path="/{slug}", status_code=status.HTTP_204_NO_CONTENT)
async def archive_product(slug:str, service: ProductServiceDep) -> None:
	"""Archive a product in the catalog."""
	await service.archive_product(slug)



