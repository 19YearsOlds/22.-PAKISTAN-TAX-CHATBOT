from transformers import TrainingArguments, Trainer


with open("pakistan_tax_faqs.txt", "r", encoding="utf-8") as f:
    data = f.readlines()


train_args = TrainingArguments(
    output_dir="./llama3_pakistan_tax",
    per_device_train_batch_size=4,
    num_train_epochs=3,
)

trainer = Trainer(
    model=model,
    args=train_args,
    train_dataset=data,
)

trainer.train()
print("✅ Training Complete!")