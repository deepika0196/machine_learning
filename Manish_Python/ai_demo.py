import openai
import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import httpx
 
# Define the authentication URL and credentials.
auth = "https://api.uhg.com/oauth2/token"
scope = "https://api.uhg.com/.default"
grant_type = "client_credentials"
 
# Use an asynchronous client to make a POST request to the auth URL.
async with httpx.AsyncClient() as client:
    body = {
        "grant_type": grant_type,
        "scope": scope,
        "client_id": "d98c6ada-97fc-43d9-a6e0-ee2edf73a1ae", #05ec81c4-5c32-41c4-a367-9f987228f962,
        "client_secret": "EhN0fZDaU2EHi5cyrukxyGicfRubGsdD5Wl",
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    resp = await client.post(auth, headers=headers, data=body, timeout=60)
    print(resp)
    access_token = resp.json()["access_token"]
 
    # Define the deployment name, model usage type, and project ID.
    deployment_name = "gpt-4.1_2025-04-14"
 
    # Define the Azure OpenAI endpoint and API version.
    shared_quota_endpoint = "https://api.uhg.com/api/cloud/api-management/ai-gateway/1.0"
    azure_openai_api_version="2025-01-01-preview"
    embedding_models=get_models_with_capabilities()
	
	if not embedding_models or not chat_completion_models:
    if not embedding_models:  
        raise ValueError("No embedding models found")  
    if not chat_completion_models:  
        raise ValueError("No completion models found")  
	# selecting an embedding and completion model        
	embedding_model = embedding_models[0]
    generation_model = chat_completion_models[0]
	
    print("Available Embedding Models:", embedding_models) 
    #"\n" "Using Embedding Model:", embedding_model, "\n" "Available Chat Completion Models:", chat_completion_models, "\n" "Using Chat Completion Model:", generation_model)
 
    # Initialize the OpenAI client.
    oai_client = openai.AzureOpenAI(
        azure_endpoint=shared_quota_endpoint,
        api_version=azure_openai_api_version,
        azure_deployment=deployment_name,
        azure_ad_token=access_token,
        default_headers={
            "projectId": "f896d537-8155-4c0a-a56b-facecbbd8a13",
            # "x-upstream-env": "stg"
        }
    )