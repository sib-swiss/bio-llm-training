with torch.inference_mode():
    hidden = model.esm(**inputs, output_attentions=False, output_hidden_states=False).last_hidden_state

hidden.shape
