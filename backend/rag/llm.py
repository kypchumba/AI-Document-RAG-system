from functools import lru_cache

from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline


MODEL_NAME = "google/flan-t5-small"


@lru_cache(maxsize=1)
def get_generator():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return pipeline("text2text-generation", model=model, tokenizer=tokenizer)


def generate_grounded_answer(question: str, context: str) -> str:
    prompt = (
        "Answer the question using only the provided context. "
        "If the answer is not in the context, say you could not find it.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    generator = get_generator()
    output = generator(prompt, max_new_tokens=160, do_sample=False)
    return output[0]["generated_text"].strip()
