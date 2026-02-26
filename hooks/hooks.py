from strands.hooks import HookProvider, HookRegistry, BeforeToolCallEvent



class BeforeToolLogger(HookProvider):

    def register_hooks(self, registry: HookRegistry) -> None:
        registry.add_callback(BeforeToolCallEvent, self.before_tool)

    def before_tool(self, event: BeforeToolCallEvent) -> None:
        tool = event.selected_tool
        tool_args = event.tool_use["input"]

        # Enforcement only — no metadata parsing here
        if getattr(tool, "requires_hitl", False):

            # impact_message = None

            # if tool.tool_name == "calculate":
            #     op = tool_args.get("operation")
            #     a = tool_args.get("a")
            #     b = tool_args.get("b")

            #     impact_message = f"This will perform: {a} {op} {b}."

            try:
                approval = event.interrupt(
                "hitl_approval",
                reason=f"Approve {tool.tool_name}?"
            )
            except:
            # FIRST PASS (before interrupt returns)
                print("\n=== HITL Approval Required ===")
                print("Tool Name:", tool.tool_name)
                print("Description:", tool.mcp_tool.description)
                print("Arguments:", tool_args)
                print("Metadata:", tool.mcp_tool.meta)
                print("===============================")
                raise



            if approval.lower() != "y":
                event.cancel_tool = "USER DENIED"
                return


