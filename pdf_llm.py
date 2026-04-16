from llama_index.core import SimpleDirectoryReader
from llama_index.llms.ollama import Ollama

from llm import MODEL_NAME, build_prompt, read_json


def extract_from_pdf(file_path):
    documents = SimpleDirectoryReader(input_files=[str(file_path)]).load_data()
    text = "\n".join(document.text for document in documents)
    llm = Ollama(model=MODEL_NAME)
    response = llm.complete(build_prompt(text))
    return read_json(str(response))
