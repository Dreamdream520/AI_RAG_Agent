# from langchain_community.chat_models.tongyi import ChatTongyi
# from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_ollama import ChatOllama, OllamaEmbeddings

model = OllamaEmbeddings(model="deepseek-r1:7b")

# print(model.embed_query("你是谁，能做什么？"))
print(model.embed_documents(['你好', '你号', '尼好']))

# messages = [
#     ("system", "你是一个专业的问答机器人"),
#     ("human", "你是谁，能做什么？"),
#     ("assistant", "我是一个专业的问答机器人，你可以回答用户的问题"),
#     ("human", "你写一个函数，实现将一个字符串倒置输出")
# ]
#
# res = chat.stream(input=messages)
#
# for chunk in res:
#     print(chunk.content, end="", flush=True)
