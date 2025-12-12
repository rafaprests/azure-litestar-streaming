from agents import Agent, ModelSettings, Runner
from tools import generate_image, edit_image
import logging
from openai.types.responses import ResponseTextDeltaEvent
from litestar.datastructures import UploadFile
logger = logging.getLogger("stream-debug")

agent = Agent(
    name="agent",
    instructions="You can generate and edit images using your tools.",
    model="gpt-4o",
    model_settings=ModelSettings(temperature=0, max_tokens=2048),
    tools=[generate_image, edit_image],
)

async def bot_request(input_text: str, images: list[UploadFile]):

    messages = []

    if input_text:
        messages.append({"role": "user",
                        "content": input_text})
        
    for img in images:
        file = img.filename.rsplit(".", 1)[-1].lower()
        bytes_data = await img.read()

        messages.append({"type": "image",
                         "image": bytes_data,
                         "file_type": file})
        

    logger.debug("iniciando streaming")

    response = Runner.run_streamed(agent, messages)
    logger.debug(f"response: {response}")

    # img_url = ""

    logger.debug(response)

    async for event in response.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            delta = event.data.delta

            yield f"data: {delta}\n\n"

    yield "data: [DONE]\n\n"
