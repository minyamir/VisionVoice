from fastapi import APIRouter
from pydantic import BaseModel

from app.engine.command_parser import command_parser
from app.engine.workflow_engine import workflow_engine


router = APIRouter(
    prefix="/command",
    tags=["Command"]
)


# ==========================================================
# REQUEST MODEL
# ==========================================================

class CommandRequest(BaseModel):

    text: str


# ==========================================================
# COMMAND ENDPOINT
# ==========================================================

@router.post("")
def execute_command(
    request: CommandRequest
):

    # ------------------------------------------------------
    # Get user text
    # ------------------------------------------------------

    text = request.text.strip()


    if not text:

        return {
            "success": False,
            "response": "Command text is required."
        }


    print()
    print("--------------------------------")
    print("API COMMAND")
    print("--------------------------------")

    print(
        f"USER COMMAND: {text}"
    )


    # ------------------------------------------------------
    # Parse command
    # ------------------------------------------------------

    command = command_parser.parse(
        text
    )


    print(
        f"PARSED COMMAND: {command}"
    )


    # ------------------------------------------------------
    # Process workflow
    # ------------------------------------------------------

    result = workflow_engine.process(
        command
    )


    print(
        f"WORKFLOW RESULT: {result}"
    )


    # ------------------------------------------------------
    # Return API response
    # ------------------------------------------------------

    return {
        "success": result.get(
            "success",
            False
        ),

        "text": text,

        "command": command,

        "response": result.get(
            "response"
        ),

        "workflow_state":
            workflow_engine.state
    }