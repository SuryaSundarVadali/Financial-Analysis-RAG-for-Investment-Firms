import openai
from utils.logger import logger

def generate_report(data, prompt_template="Summarize the following financial data:"):
    """Generate investment or compliance report from data using OpenAI GPT."""
    prompt = f"{prompt_template}\n{data}"
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        report = response.choices[0].message.content
        logger.info("Generated report using OpenAI GPT.")
        return report
    except Exception as e:
        logger.error(f"Error generating report: {e}")
        return None
