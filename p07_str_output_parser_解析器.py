from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
# from langchain_ollama import ChatOllama
from langchain_community.chat_models.tongyi import ChatTongyi

parser = StrOutputParser()
# model = ChatOllama(model="deepseek-r1:7b")

# 直接在代码中设置环境变量（更可靠）
model = ChatTongyi(model="qwen3-max")

prompt = PromptTemplate.from_template(
    "我的邻居姓：{lastname}，刚生了{gender}，请起名"
)

chain = prompt | model | parser | model

# res = chain.invoke({"lastname": "王", "gender": "男"})
# print(res.content)

for chunk in chain.stream({"lastname": "王", "gender": "男"}):
    print(chunk.content, end="", flush=True)
