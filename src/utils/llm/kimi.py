from promplate.llm.openai import AsyncChatComplete, AsyncChatGenerate, AsyncChatOpenAI
from promplate_trace.auto import patch

from ..config import env
from .common import client
from .dispatch import link_llm


@link_llm("k3.1-pro")
class Kimi(AsyncChatOpenAI):
    complete = staticmethod(
        patch.chat.acomplete(AsyncChatComplete(http_client=client, base_url=env.kimi_base_url, api_key=env.kimi_api_key))
    )
    generate = staticmethod(
        patch.chat.agenerate(AsyncChatGenerate(http_client=client, base_url=env.kimi_base_url, api_key=env.kimi_api_key))
    )


kimi = Kimi()
