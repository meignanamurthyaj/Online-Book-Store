# Configuration file for the Online Book Store Management System    
# This file contains the configuration settings for the application, 
# including database connection parameters and project metadata.
# import os means that we are importing the os module, which provides a way of
#  using operating system dependent functionality like reading or writing to the file system,
#  getting environment variables, and more.
#  In this context, it is used to construct file paths in a way that is compatible
#  across different operating systems.
import os

# class Settings is a configuration class that holds various settings for the application.
# template_dir is a class variable that defines the directory where HTML templates are stored.
class Settings:
    PROJECT_TITLE: str = "Online Book Store Management System"
    TEMPLATE_DIR: str = os.path.join(os.path.dirname(__file__), "templates")
    
    # MySQL Database Connection parameters (Adjust these to match your local setup)
    DB_HOST: str = "localhost"
    DB_USER: str = "root"          # Your MySQL Username
    DB_PASSWORD: str = "Meignanam@1992"  # Your MySQL Password
    DB_NAME: str = "book_store_db"
    
# settings is an instance of the Settings class, which can be used throughout the application
#  to access configuration settings.
settings = Settings()