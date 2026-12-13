import json
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

root = Path(__file__).parent
model_dir = root / "weights" / "qwen3-0.6b"
out_path = root / "reference" / "reference.pt"

prompts = json.loads((root / "prompts.json").read_text())

tokenizer = AutoTokenizer.from_pretrained(model_dir)
model = AutoModelForCausalLM.from_pretrained(model_dir, dtype=torch.float32)
model.eval()

results = []
with torch.no_grad():
    for prompt in prompts:
        encoded = tokenizer(prompt, return_tensors="pt")
        input_ids = encoded.input_ids
        logits = model(input_ids).logits[0, -1].clone()
        generated = model.generate(
            input_ids,
            attention_mask=encoded.attention_mask,
            max_new_tokens=20,
            do_sample=False,
            temperature=None,
            top_p=None,
            top_k=None,
        )[0, input_ids.shape[1]:].clone()
        results.append({
            "prompt": prompt,
            "input_ids": input_ids[0].clone(),
            "last_logits": logits,
            "greedy_ids": generated,
            "greedy_text": tokenizer.decode(generated),
        })
        print(f"{input_ids.shape[1]:>4} tokens -> {tokenizer.decode(generated)!r}")

out_path.parent.mkdir(exist_ok=True)
torch.save(results, out_path)
print(f"saved {len(results)} references to {out_path}")
