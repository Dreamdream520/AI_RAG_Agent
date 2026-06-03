from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_ollama.llms import OllamaLLM

model = OllamaLLM(model="deepseek-r1:7b")

# 示例的模板
example_template = PromptTemplate.from_template("单词：{word}, 反义词：{antonym}")

# 示例的动态数据注入，要求是list内部套字典
example_data = [
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"}
]

few_shot_template = FewShotPromptTemplate(
    example_prompt=example_template,  # 示例数据的模板
    examples=example_data,  # 示例的数据，注入动态数据
    prefix="告诉我单词的反义词，我提供如下的示例：",  # 示例之前的提示词
    suffix="基于前面的示例告诉我，{input_word}的反义词是？",  # 示例之后的提示词
    input_variables=['input_word']  # 声明在前缀或后缀中需要注入的变量名
)

prompt_text = few_shot_template.invoke(input={"input_word": "左"}).to_string()
print(prompt_text)

print(model.invoke(input=prompt_text))
