MODEL_NAME = "zhihan1996/DNABERT-2-117M"

# Load the tokeniser
# Use a maximum length of 512bp
# Pad on the left side only
tokeniser = transformers.AutoTokenizer.from_pretrained(
    MODEL_NAME,
    model_max_length=512,
    padding_side="left",
    use_fast=True,
    trust_remote_code=True,
)

# Get the tokenised output
tokens = tokeniser.tokenize(sequence)
print(tokens)

# Get the input_ids
input_ids = tokeniser(sequence)["input_ids"]
print(input_ids)

# Decode the input_ids
decoded = tokeniser.decode(input_ids)
print(decoded)