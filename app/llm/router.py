from app.llm.base import LLMAdapter


class LLMRouter:

    def __init__(
        self,
        providers: list[LLMAdapter],
    ):
        self.providers = providers

    async def generate(
        self,
        messages,
        tools=None,
    ):
        """
        Try providers in priority order.

        A provider may pass its health check but still fail during
        the actual request, for example because of rate limits.
        If that happens, automaticalxly try the next provider.
        """

        last_error = None

        for provider in self.providers:

            print(
                f"[LLM Router] Trying {provider.name}..."
            )

            try:

                response = await provider.generate(
                    messages=messages,
                    tools=tools,
                )

                print(
                    f"[LLM Router] Selected {provider.name}"
                )

                return response

            except Exception as exc:

                last_error = exc

                print(
                    f"[LLM Router] {provider.name} failed: "
                    f"{type(exc).__name__}: {exc}"
                )

                print(
                    f"[LLM Router] Falling back..."
                )

        raise RuntimeError(
            "All LLM providers failed."
        ) from last_error
