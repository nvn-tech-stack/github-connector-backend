from pydantic_settings import BaseSettings ,SettingsConfigDict
 

class Settings(BaseSettings):
    github_client_id:str
    github_client_secret:str
    github_base_url:str
    github_api_url:str
    frontend_url:str

    model_config=SettingsConfigDict(env_file=".env")


env=Settings()


