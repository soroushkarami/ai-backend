from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",    # if a required variable isn't in the real OS environment, look in a file called .env
        env_file_encoding="utf-8", 
        extra="ignore"  # if the environment (or .env) has variables I didn't declare as fields, ignore them
        )

    # the actual fields (Python's annotated-attribute syntax):
    # this class has a field A of type a; find an env var for it, raise if missing.
    database_url: str
    redis_url: str
    secret_key: str


settings = Settings()   # The moment this line runs, Pydantic checks every field:
                        # Is DATABASE_URL a real environment variable? If yes → use it.
                        # If not, is it in the .env file (since env_file=".env")? If yes → use it.
                        # If neither → raise ValidationError: database_url Field required.