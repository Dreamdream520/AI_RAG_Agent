from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi

json_parser = JsonOutputParser()
str_parser = StrOutputParser()

model = ChatTongyi(model="qwen3-max", streaming=True)

first_prompt = PromptTemplate.from_template(
    "我的邻居姓：{lastname}，刚生了{gender}，请帮忙起名字，不要取名为张婉清"
    "用json格式输出，key为name，value为姓名，请严格按照要求输出"
)

second_prompt = PromptTemplate.from_template(
    "姓名：{name}，请帮我解释含义"
)

chain = first_prompt | model | json_parser | second_prompt | model | str_parser

for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk, end="", flush=True)
