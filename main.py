import os
import http.client
import json
from urllib import error
from dotenv import load_dotenv
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential


def main():
    global cog_key
    global cog_endpoint
    try:
        load_dotenv()
        cog_key = os.getenv("COG_SERVICE_KEY")
        cog_endpoint = os.getenv("COG_SERVICE_ENDPOINT")
        userText = ""
        while userText.lower() != "quit":
            userText = input("Enter text to analyze (or quit to exit): ")
            if userText.lower() != "quit":
                print(f"Analyzing: {userText}")
                GetLanguageRest(userText)
                print("*" * 20)
                GetLanguageSDK(userText)
            else:
                print("Exiting program")

    except Exception as e:
        print("Error loading environment variables: ", e)


def GetLanguageSDK(text):
    credential = AzureKeyCredential(cog_key)
    # credential = DefaultAzureCredential()  # use with: az login
    client = TextAnalyticsClient(endpoint=cog_endpoint, credential=credential)

    detected_language = client.detect_language(documents=[text])

    for doc in detected_language:
        print(
            f"Lng: {doc.primary_language}, "
            f"({doc.primary_language.iso6391_name}), "
            f"Score: {doc.primary_language.confidence_score}"
        )


def GetLanguageRest(text):
    # payload
    jsonBody = {
        "documents": [
            {"id": "1", "text": text}
        ]
    }
    # security
    headers = {
        "Ocp-Apim-Subscription-Key": cog_key,
        "Content-Type": "application/json",
    }
    # target
    uri = cog_endpoint.rstrip("/").replace("https://", "")
    conn = http.client.HTTPSConnection(uri)
    try:
        conn.request(
            "POST",
            "/text/analytics/v3.1/languages?",
            str(jsonBody).encode("utf-8"),
            headers,
        )
        response = conn.getresponse()
        data = response.read().decode("utf-8")

        if response.status == 200:
            print("API call successful.")
            results = json.loads(data)
            print("dumps: ", json.dumps(results, indent=2))

            for doc in results.get("documents", []):
                print(
                    "Language: ",
                    doc.get("detectedLanguage", {}).get("name", "Unknown"),
                )
        else:
            print("Error in API call: ", response.status, response.reason)

    except error.HTTPError as e:
        print("HTTP error: ", e.code, e.reason)


if __name__ == "__main__":
    main()
