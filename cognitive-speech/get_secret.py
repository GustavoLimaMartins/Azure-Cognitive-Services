import os
from dotenv import load_dotenv
from azure.identity import EnvironmentCredential
from azure.keyvault.secrets import SecretClient

load_dotenv()
key_vault_name = os.getenv("KEY_VAULT_NAME")
key_url = f"https://{key_vault_name}.vault.azure.net/"



class VariablesManagement:
    @property
    def client(self):
        credential = EnvironmentCredential()
        client = SecretClient(vault_url=key_url, credential=credential)
        return client
    
    def __init__(self):
        client = self.client
        secret_key_name = "azure-key"
        self.KEY = client.get_secret(secret_key_name).value
        region_name = "azure-region"
        self.REGION = client.get_secret(region_name).value

secrets = VariablesManagement()
print(f"Retrieved secret value: {secrets.KEY}")
print(f"Retrieved region value: {secrets.REGION}")
