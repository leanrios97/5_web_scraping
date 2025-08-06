from .settings import get_setting

settings = get_setting()

def get_db_url() -> str:
    return (
        f"postgresql://{settings.db_user}:{settings.db_password}@"
        f"{settings.db_host}:{settings.db_port}/{settings.db_name}"
    )


if __name__ == '__main__': 
    try: 
        print("Cadena conexion: ", get_db_url())
    except Exception as e: 
        print(f"Error: {e}")