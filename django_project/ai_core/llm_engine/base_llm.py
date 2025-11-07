from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

class BaseLLMEngine:
    def __init__(self, llm, provider="unknown", model_name="unknown", callbacks=None):
        self.llm = llm
        self.provider = provider
        self.model_name = model_name
        self.callbacks = callbacks or []

    def run(self, prompt_template, input_vars):
        prompt = PromptTemplate.from_template(prompt_template)
        chain = LLMChain(llm=self.llm, prompt=prompt, callbacks=self.callbacks)
        return chain.run(**input_vars)
