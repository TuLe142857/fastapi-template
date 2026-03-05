from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field, MySQLDsn, RedisDsn, PostgresDsn, model_validator, SecretStr
from typing import Literal
class Settings(BaseSettings):
    """
    Any attribute of type `SecretStr` is automatically validated to ensure that its
    value is not set to the default insecure placeholder `'changethis'`.
    """
    model_config = SettingsConfigDict(
        env_ignore_empty=True,
    )

    ENVIRONMENT: Literal["development", "production"]

    JWT_SECRET_KEY: SecretStr
    JWT_ALGORITHM: str
    JWT_ACCESS_TOKEN_EXPIRES: int
    JWT_REFRESH_TOKEN_EXPIRES: int

    SMTP_SERVER: str
    SMTP_PORT: int = 587
    SMTP_USER: str
    SMTP_SEND_FROM: str
    SMTP_PASSWORD: SecretStr


    MYSQL_HOST: str
    MYSQL_PORT: int = 3306
    MYSQL_DATABASE: str
    MYSQL_USER: str
    MYSQL_PASSWORD: SecretStr

    @computed_field
    @property
    def MYSQL_URI(self) -> MySQLDsn:
        return MySQLDsn.build(
            scheme="mysql+pymysql",
            username=self.MYSQL_USER,
            password=self.MYSQL_PASSWORD.get_secret_value(),
            host=self.MYSQL_HOST,
            port=self.MYSQL_PORT,
            path=self.MYSQL_DATABASE
        )
    

    REDIS_HOST: str
    REDIS_USER: str
    REDIS_PASSWORD: SecretStr
    REDIS_PORT: int = 6379

    def get_redis_uri(self, db:int=0) -> RedisDsn:
        """
        Use for multi redis db access
        For normal use case, use REDIS_URI (db 0)
        """
        return RedisDsn.build(
            scheme="redis",
            username=self.REDIS_USER,
            password=self.REDIS_PASSWORD.get_secret_value(),
            host=self.REDIS_HOST,
            path=str(db)
        )
    
    @computed_field
    @property
    def REDIS_URI(self) -> RedisDsn:
        return self.get_redis_uri(db=0)
    

    S3_ACCESS_KEY: str
    S3_SECRET_KEY: SecretStr
    S3_ENDPOINT_URL: str
            
    @model_validator(mode="after")
    def _validate_secret(self):
        for field_name, field_value in self.__dict__.items():
            if not isinstance(field_value, SecretStr):
                continue
            if field_value.get_secret_value() == "changethis":
                raise ValueError(f"he value of {field_name} is 'changethis'. For security, please change it.")
        return self
    
settings = Settings()