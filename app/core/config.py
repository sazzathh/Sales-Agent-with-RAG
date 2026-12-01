from functools import lru_cache

from pydantic import SecretStr,Field
from pydantic_settings import BaseSettings,SettingsConfigDict
from sqlalchemy.engine import URL

class Settings(BaseSettings):
	APP_NAME: str = 'Sales Agent'
	DEBUG: bool = False

	DB_HOST: str = "db"
	DB_PORT: int = 5432
	DB_USER: str = "postgres"
	DB_PASSWORD: SecretStr = SecretStr(secret_value=("postgres"))
	DB_NAME: str = "sales_agent"
	DB_SCHEMA: str = "sales_agent"

	GEMINI_API_KEY: SecretStr = SecretStr(secret_value=("YOUR_GEMINI_API_KEY"))
	GEMINI_MODEL: str = "gemini-2.5-flash-lite"
	EMBEDDING_URL: str = "http://localhost:8090" 

	JWT_SECRET_KEY : SecretStr = Field(min_length=32)
	JWT_ALGORITHM : str = "HS256"
	ACCESS_TOKEN_MINUTES : int = 30

	@property
	def DATABASE_URL(self)->URL:
		return URL.create(
			drivername = "postgresql+asyncpg",
			username = self.DB_USER,
			password = self.DB_PASSWORD.get_secret_value(),
			host = self.DB_HOST,
			port = self.DB_PORT,
			database = self.DB_NAME
		)



	model_config = SettingsConfigDict(
		env_file = '.env',
		env_file_encoding = 'utf-8',
		extra = 'ignore'
	)

@lru_cache()
def get_settings():
	return Settings()

