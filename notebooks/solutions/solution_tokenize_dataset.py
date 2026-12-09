
# Get only the test section of the dataset
test_dataset = dataset["test"]
print(test_dataset)


# Tokenise all the sequences in the column
tokenised_dataset = test_dataset.map(tokenise_batch, batched=True, batch_size=64)
print(tokenised_dataset)