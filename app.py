import os
import json
import hvac

class Config:
    def __init__(self):
        self.db_host = None
        self.db_port = None  
        self.db_name = None
        self.db_user = None
        self.db_password = None
        self.api_key = None
        self.secret_token = None
        self.source = "Unknown"
        
    def load_from_env(self):
        self.source = "Environment Variables"
        self.db_host = os.getenv('DB_HOST')
        self.db_port = os.getenv('DB_PORT')
        self.db_name = os.getenv('DB_NAME') 
        self.db_user = os.getenv('DB_USER')
        self.db_password = os.getenv('DB_PASSWORD')
        self.api_key = os.getenv('API_KEY')
        self.secret_token = os.getenv('SECRET_TOKEN')
        
    def load_from_file(self):
        self.source = "Config File"
        try:
            with open('config.json', 'r') as f:
                data = json.load(f)
                self.db_host = data.get('db_host')
                self.db_port = data.get('db_port')
                self.db_name = data.get('db_name')
                self.db_user = data.get('db_user')
                self.db_password = data.get('db_password')
                self.api_key = data.get('api_key')
                self.secret_token = data.get('secret_token')
        except FileNotFoundError:
            print("config.json not found")
            
    def load_from_vault(self):
        self.source = "HashiCorp Vault"
        try:
            client = hvac.Client(
                url=os.getenv('VAULT_URL', 'http://localhost:8200'),
                token=os.getenv('VAULT_TOKEN')
            )
            if client.is_authenticated():
                secret = client.secrets.kv.v2.read_secret_version(path='secret/app-config')
                data = secret['data']['data']
                self.db_host = data.get('db_host')
                self.db_port = data.get('db_port')
                self.db_name = data.get('db_name')
                self.db_user = data.get('db_user')
                self.db_password = data.get('db_password')
                self.api_key = data.get('api_key')
                self.secret_token = data.get('secret_token')
                print("Vault secrets loaded successfully")
            else:
                print("Vault authentication failed")
        except Exception as e:
            print(f"Vault error: {e}")
            
    def validate(self):
        required = [self.db_host, self.db_port, self.db_name, 
                   self.db_user, self.db_password, self.api_key, self.secret_token]
        return all(required)
        
    def display(self):
        print(f"Configuration Source: {self.source}")
        print(f"DB: {self.db_user}@{self.db_host}:{self.db_port}/{self.db_name}")
        print(f"Secrets: {'OK' if self.validate() else 'Bad'}")

def main():
    print("SECRETS PROVISIONING DEMO")
    
    config = Config()
    
    if os.getenv('USE_VAULT') == 'true':
        config.load_from_vault()
    elif os.path.exists('config.json'):
        config.load_from_file()
    else:
        config.load_from_env()
    
    if config.validate():
        config.display()
        print("App started successfully!")
    else:
        config.display()
        print("Missing configuration!")

if __name__ == "__main__":
    main()
