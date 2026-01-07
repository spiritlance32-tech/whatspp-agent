from workflows.image_flow import handle_image
from workflows.command_flow import handle_command

async def route_message(payload: dict):
    if "image" in str(payload).lower():
        return await handle_image(payload)
    return await handle_command(payload)
