from promplate.llm.openai import AsyncChatOpenAI
from promplate_trace.auto import patch

from ..config import env
from .common import client
from .dispatch import link_llm

llm = AsyncChatOpenAI(
    http_client=client,
    base_url=env.openrouter_base_url,
    api_key=env.openrouter_api_key,
    default_headers={
        # Site information for rankings on openrouter.ai
        "HTTP-Referer": "https://github.com/promplate",
        "X-Title": "Promplate",
    },
)


@link_llm("nvidia/nemotron-3.5-super-vl:free")
@link_llm("nvidia/nemotron-3-ultra-550b-a55b:free")
@link_llm("particle-ai/particle-1:free")
@link_llm("recursive/flint-v1.1:free")
@link_llm("~recursive/flint-latest:free")
@link_llm("stealth/tinsel-alpha")
class OpenRouter(AsyncChatOpenAI):
    complete = staticmethod(patch.chat.acomplete(llm.complete))
    generate = staticmethod(patch.chat.agenerate(llm.generate))


openrouter = OpenRouter()
