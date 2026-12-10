# create a mask for the residue: attention==1 AND not a special token
residue_mask = inputs['attention_mask'] * (1-inputs['special_tokens_mask'])
# expand the mask to the embedding's dimension
residue_mask = residue_mask.unsqueeze(-1).expand(hidden.last_hidden_state.size()).to(bool)

mean_embed_layer0 = (hidden.hidden_states[0]*residue_mask).sum( 1 ) / residue_mask.sum(1)
# create a mask for the residue: attention==1 AND not a special token
residue_mask = inputs['attention_mask'] * (1-inputs['special_tokens_mask'])
# expand the mask to the embedding's dimension
residue_mask = residue_mask.unsqueeze(-1).expand(hidden.last_hidden_state.size()).to(bool)

# compute the average across each hidden layer
mean_embed = torch.zeros( ( hidden.last_hidden_state.shape[0] ,
                            hidden.last_hidden_state.shape[2] ) ) 

for h in hidden.hidden_states:
    mean_embed += (h*residue_mask).sum( 1 ) / residue_mask.sum(1)

mean_embed /= len(hidden.hidden_states)
mean_embed
