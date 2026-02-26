

# #2nd one is for convo id 

# from strands import Agent
# from strands.tools.mcp.mcp_client import MCPClient
# from mcp.client.streamable_http import streamablehttp_client
# from hooks.hooks import BeforeToolLogger

# import uuid
# from .state_manager import save_state, load_state


# def create_transport():
#     return streamablehttp_client("http://127.0.0.1:8000/mcp/")


# mcp_client = MCPClient(create_transport)

# with mcp_client:
#     tools = mcp_client.list_tools_sync()

#     # Mark tools requiring HITL
#     for tool in tools:
#         meta = tool.mcp_tool.meta or {}
#         annotation = meta.get("mcpToolAnnotation", {})
#         human_review = annotation.get("humanReview", {})

#         tool.requires_hitl = human_review.get("requiresHumanReview", False)
#         tool.hitl_description = human_review.get("description")

#     agent = Agent(
#         tools=tools,
#         hooks=[BeforeToolLogger()],
#         system_prompt=(
#             "You MUST use tools to answer questions. "
#             "If a tool execution is cancelled or denied, "
#             "respond ONLY with 'Tool execution was denied by user.' "
#             "Do NOT provide answers from your own knowledge."
#         )
#     )

#     #  Conversation ID
#     conversation_id = input("Enter conversation id (or press enter for new): ")

#     if not conversation_id:
#         conversation_id = str(uuid.uuid4())
#         print("New conversation id:", conversation_id)

#     saved_state = load_state(conversation_id)

#     while True:

#         current_input = None

#         #  Resume previous pending request
#         if saved_state and saved_state.get("pending"):

#             print("\nResuming previous pending request...\n")

#             current_input = saved_state["last_user_input"]
#             result = agent(current_input)

#             saved_state = None

#         else:
#             user_input = input("Enter your question (or 'quit' to exit): ")

#             if user_input.lower() in ("quit", "q"):
#                 break

#             current_input = user_input
#             result = agent(current_input)

#             # Save initial state
#             save_state(conversation_id, {
#                 "last_user_input": current_input,
#                 "pending": False
#             })

#         #  Handle HITL interrupts
#         while result.stop_reason == "interrupt":

#             # Mark as pending
#             save_state(conversation_id, {
#                 "last_user_input": current_input,
#                 "pending": True
#             })

#             for interrupt in result.interrupts:
#                 print(f"\n{interrupt.reason}")
#                 response = input("Approve? (y/n): ")

#                 responses = [{
#                     "interruptResponse": {
#                         "interruptId": interrupt.id,
#                         "response": response
#                     }
#                 }]

#                 result = agent(responses)

#             # Interrupt resolved
#             save_state(conversation_id, {
#                 "pending": False
#             })

#             saved_state = None

#         print()


#this one working fine

from strands import Agent
from strands.session.file_session_manager import FileSessionManager
from strands.tools.mcp.mcp_client import MCPClient
from mcp.client.streamable_http import streamablehttp_client

from hooks.hooks import BeforeToolLogger
import uuid
import os



def create_transport():
    return streamablehttp_client("http://127.0.0.1:8000/mcp/")


def main():

    # Conversation ID
    conversation_id = input( "Enter conversation id (or press enter for new): ").strip()

    if not conversation_id:
        conversation_id = str(uuid.uuid4())
        print("New conversation id:", conversation_id)

    # Session Manager
    session_manager = FileSessionManager(
        session_id=conversation_id,
        storage_dir="./sessions"
    )

    interrupt_file = f"pending_{conversation_id}.txt"

    # MCP Client
    mcp_client = MCPClient(create_transport)

    with mcp_client:

        tools = mcp_client.list_tools_sync()

        # Mark tools requiring HITL
        for tool in tools:
            meta = tool.mcp_tool.meta or {}
            annotation = meta.get("mcpToolAnnotation", {})
            human_review = annotation.get("humanReview", {})

            tool.requires_hitl = human_review.get(
                "requiresHumanReview", False
            )

        #  Create Agent
        agent = Agent(
            tools=tools,
            hooks=[BeforeToolLogger()],
            session_manager=session_manager,
            system_prompt=(
                "You MUST use tools to answer questions.\n"
                "Use 'add' tool for addition.\n"
                "Use 'subtract' tool for subtraction.\n"
                "If a tool execution is cancelled or denied, "
                "respond ONLY with 'Tool execution was denied by user.' "
                "Do NOT provide answers from your own knowledge."
            ),
        )

      
        #  Resume Mode (if previously interrupted)
        if os.path.exists(interrupt_file):

            print("\nResuming previous pending request...\n")

            with open(interrupt_file, "r") as f:
                interrupt_id = f.read().strip()

            approval = input()

            responses = [{
                "interruptResponse": {
                    "interruptId": interrupt_id,
                    "response": approval
                }
            }]

            agent(responses)
            os.remove(interrupt_file)
            return

        while True:

            user_input = input("Enter your question (or 'quit' to exit): ").strip()

            if user_input.lower() in ("quit", "q"):
                break

            result = agent(user_input)

            # Handle interrupt
            if result.stop_reason == "interrupt":

                for interrupt in result.interrupts:
                    print("\n=== HITL Approval Required ===")
                    print(interrupt.reason)

                    # Save interrupt ID BEFORE asking approval
                    with open(interrupt_file, "w") as f:
                        f.write(interrupt.id)
                    approval = input("Approve? (y/n): ")

                    responses = [{
                        "interruptResponse": {
                            "interruptId": interrupt.id,
                            "response": approval
                        }
                    }]

                    agent(responses)

                    os.remove(interrupt_file)
                    print()

                continue


if __name__ == "__main__":
    main() 


