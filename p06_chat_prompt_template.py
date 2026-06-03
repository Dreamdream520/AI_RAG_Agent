from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama

model = ChatOllama(model="deepseek-r1:7b")

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，擅长作中文不要用英文写的诗。"),
        MessagesPlaceholder("history"),
        ("human", "请再来一首唐诗")
    ]
)

history_data = [
    ("human", "你来写一首唐诗"),
    ("ai", "床前明月光，疑是地上霜，举头望明月，低头思故乡。"),
    ("human", "好诗,请再来一首诗"),
    ("ai", "锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦。"),
]

# prompt_text = chat_prompt_template.invoke({"history": history_data}).to_string()
# print(prompt_text)

# res = model.invoke(prompt_text)
# print(res.content)

chain = chat_prompt_template | model

# res = chain.invoke({"history": history_data})
# print(res.content)

for chunk in chain.stream({"history": history_data}):
    print(chunk.content, end="", flush=True)
