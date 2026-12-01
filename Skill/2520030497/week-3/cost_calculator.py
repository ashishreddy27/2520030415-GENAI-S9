
# cost_calculator.py

# Add the actual prices for your selected Gemini model
# per 1 million tokens after checking Google's pricing page.
# None means pricing has not been configured.

PRICING = {
    "gemini-3.8-flash": {
        "input": None,
        "output": None
    }
}


def calculate_cost(provider, model, input_tokens, output_tokens):

    # Ollama runs locally
    if provider == "OllamaProvider":
        return 0.0

    rates = PRICING.get(model)

    if rates is None:
        return None

    if rates["input"] is None or rates["output"] is None:
        return None

    input_cost = (
        input_tokens * rates["input"]
    ) / 1_000_000

    output_cost = (
        output_tokens * rates["output"]
    ) / 1_000_000

    total_cost = input_cost + output_cost

    return round(total_cost, 10)
