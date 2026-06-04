from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
# from langchain_ollama import ChatOllama
from langchain_community.chat_models.tongyi import ChatTongyi

parser = StrOutputParser()
# model = ChatOllama(model="deepseek-r1:7b")

model = ChatTongyi(model="qwen3-max")

prompt = PromptTemplate.from_template(
    "我的邻居姓：{lastname}，刚生了{gender}，请起名(只输出姓名)"
)

chain = prompt | model | parser | model | parser

# res = chain.invoke({"lastname": "王", "gender": "男"})
# print(res.content)

res: str = chain.invoke({"lastname": "王", "gender": "男"})
print(res)

# for chunk in chain.stream({"lastname": "王", "gender": "男"}):
#     print(chunk, end="", flush=True)
