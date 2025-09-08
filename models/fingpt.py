from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "AI4Finance-Foundation/FinGPT-Pretrain"

def load_fingpt():
    """Load FinGPT model for financial tasks."""
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    return tokenizer, model

def fingpt_generate(prompt, max_length=128):
    """Generate text using FinGPT."""
    tokenizer, model = load_fingpt()
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=max_length)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
