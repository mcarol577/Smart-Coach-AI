# Before running the sample:
#    pip install "azure-ai-projects>=2.1.0"

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

endpoint = "https://smartcoach-ai.services.ai.azure.com/api/projects/SmartCoach"
agent_name = "SmartCoachAI"


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(
        endpoint=endpoint,
        credential=credential,
        allow_preview=True,
    ) as project_client,
):
    # Bind the OpenAI client to the existing agent endpoint.
    openai_client = project_client.get_openai_client(agent_name=agent_name)

    # GitHub Copilot preview agents require a conversation for every Responses turn.
    conversation = openai_client.conversations.create()
    while True:
        user_message = input("\nAsk Smart Coach: ").strip()

        if not user_message:
            continue

        if user_message.lower() == "quit":
            print("Thanks for using Smart Coach!")
            break

        response = openai_client.responses.create(
            conversation=conversation.id,
            input=[{"role": "user", "content": user_message}],
        )

        print(f"\nSmart Coach: {response.output_text}")
        sources = set()

        for item in response.output:
            if item.type == "message":
                for content in item.content:
                    if content.type == "output_text":
                        for annotation in content.annotations:
                            if annotation.type == "file_citation":
                                sources.add(annotation.filename)

        if sources:
            print("\nSources:")
            for source in sorted(sources):
                print(f"- {source}")
