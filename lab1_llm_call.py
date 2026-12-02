"""Lab 1: one LLM call. Send one message to the model and print its reply."""

from common import make_model

model = make_model()
reply = model.invoke("In two short sentences: what is NDVI, and why does a paddy farmer care?")

print(reply.text)
print("---")
print("Tokens used:", reply.usage_metadata)
