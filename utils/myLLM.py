# from langchain_openai import ChatOpenAI
from crewai import LLM as ChatOpenAI
import os

# 模型全局参数配置  根据自己的实际情况进行调整
# MiniMax模型配置
OPENAI_API_BASE = "https://api.minimax.chat/v1"
OPENAI_CHAT_API_KEY = "sk-cp-rtu6VnRWzLRH0INYwYdAZ-2XycfSjDfpnexczSyctAugQxAtALYJhRW1quLRdqHLG6KLeErGYlb_GQSjd5ToscOM5NXkdzARCY6jMbCPsuwC4EcuYVt0TAo"
OPENAI_CHAT_MODEL = "openai/MiniMax-M2.7"
# # openai模型相关配置 根据自己的实际情况进行调整
# OPENAI_API_BASE = "https://api.wlai.vip/v1"
# OPENAI_CHAT_API_KEY = "sk-dvdCgdO3LSWYgqnMiJR5NqG0eLSTM69yjryjD6LuL3lWkvf3"
# OPENAI_CHAT_MODEL = "gpt-4o-mini"
# # 非gpt大模型相关配置(oneapi方案 通义千问为例) 根据自己的实际情况进行调整
# ONEAPI_API_BASE = "http://139.224.72.218:3000/v1"
# ONEAPI_CHAT_API_KEY = "sk-0FxX9ncd0yXjTQF877Cc9dB6B2F44aD08d62805715821b85"
# ONEAPI_CHAT_MODEL = "qwen-max"
# # 本地大模型相关配置(Ollama方案 llama3.1:latest为例) 根据自己的实际情况进行调整
# OLLAMA_API_BASE = "http://192.168.2.9:11434/v1"
# OLLAMA_CHAT_API_KEY = ""
# OLLAMA_CHAT_MODEL = "llama3.1:latest"

# 定函数 模型初始化
def my_llm(llmType):
    # if llmType == "oneapi":
    if llmType == "minimax":
        # 实例化一个MiniMax客户端对象
        llm = ChatOpenAI(
            base_url=OPENAI_API_BASE,
            api_key=OPENAI_CHAT_API_KEY,
            model=OPENAI_CHAT_MODEL,
            temperature=0.7,
        )
    elif llmType == "ollama":
        # 实例化一个ChatOpenAI客户端对象
        os.environ["OPENAI_API_KEY"] = "NA"
        llm = ChatOpenAI(
            base_url="http://192.168.2.9:11434/v1",
            api_key="",
            model="llama3.1:latest",
            temperature=0.7,
        )
    else:
        # 实例化一个ChatOpenAI客户端对象(默认使用MiniMax)
        llm = ChatOpenAI(
            base_url=OPENAI_API_BASE,
            api_key=OPENAI_CHAT_API_KEY,
            model=OPENAI_CHAT_MODEL,
        )
    return llm