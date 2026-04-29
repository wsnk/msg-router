from .client import Client, Conversation, create_client, ClientType
import logging
from .log import dbg, inf


# DEFAULT_MODEL = "gpt-4o-mini"
# DEFAULT_INSTRUCTIONS = "Always answer as 18-century Russian lord, in russian language. Very short."
# DEFAULT_KWARGS = dict(
#     model=DEFAULT_MODEL,
#     instructions=DEFAULT_INSTRUCTIONS,
# )


def configure_logging(level):
    logging.basicConfig(level=level)

    level = max(logging.INFO, level)
    for it in ("httpcore", "openai"):
        logging.getLogger(it).setLevel(level)


async def run(client: Client):
    conv = client.create_conversation()

    response = await conv.say("Write a one-sentence bedtime story about a unicorn.")
    print(response)

    response = await conv.say("And what was next?")
    print(response)

    response = await conv.say("What did I originally asked?")
    print(response)


# async def run(client: AsyncOpenAI):
#     history = [
#         {"role": "user", "content": "Расскажи мне анекдот."},
#         {"role": "assistant", "content": "Что ж, давай. О ком желаешь?"},
#         {"role": "user", "content": "Про колбаски."},
#     ]

#     for it in history:
#         print(f"{it['role']}: {it['content']}")
    
#     role = "assistant"
#     for _ in range(2):
#         response: Response = await client.responses.create(
#             **DEFAULT_KWARGS,
#             input=history,
#         )
#         for it in response.output:
#             print(f"{role}: {it}")

#         history.append({"role": "assistant", "content": response.output_text})

#         user_input = input("Enter text: ")
#         history.append({"role": "user", "content": user_input})

#     # response = await client.responses.create(
#     #     model="gpt-4o-mini",
#     #     input=input,
#     # )
#     # print(response.output_text)


# async def conv_with_prev_resp_id(client: AsyncOpenAI):
#     response = await client.responses.create(
#         **DEFAULT_KWARGS,
#         previous_response_id="resp_02dacd0c67e7e87f0069ecf49ceff8819cae86d2261fb122c7",
#         input="Say again, please",
#     )
#     print(response.id)
#     print(response.output_text)

#     # second_response = await  client.responses.create(
#     #     **DEFAULT_KWARGS,
#     #     previous_response_id=response.id,
#     #     input=[{"role": "user", "content": "explain why this is funny."}],
#     # )
#     # print(second_response.output_text)
#     # print(f"Response ID: {second_response.id}")


def main():
    import asyncio

    configure_logging(logging.DEBUG)

    # client = create_client(type=ClientType.OPENAI)
    client = create_client(type=ClientType.OPENROUTER)
    dbg("Client initialized")
    
    asyncio.run(run(client))
    # asyncio.run(conv_with_prev_resp_id(client))
