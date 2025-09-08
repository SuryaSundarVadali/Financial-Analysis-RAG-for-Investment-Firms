from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "BloombergGPT/bloomberggpt-1.3b"

def load_bloomberggpt():
    """Load BloombergGPT model for financial tasks."""
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    return tokenizer, model

def bloomberggpt_generate(prompt, max_length=128):
    """Generate text using BloombergGPT."""
    tokenizer, model = load_bloomberggpt()
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=max_length)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
