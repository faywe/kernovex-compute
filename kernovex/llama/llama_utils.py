# Modified by Kernovex: downstream import namespace and local paths.
# Modified by Kernovex: restrict checkpoint deserialization to weights on CPU.
import torch
from transformers import (
    LlamaConfig,
    LlamaForCausalLM,
)
from kernovex.checkpoint import fsdp_model_state_dict_rank0

def load_llama_from_config(model_name):
    config = LlamaConfig.from_pretrained(model_name)
    model = LlamaForCausalLM(config)
    return model

def load_llama_from_checkpoint(model_name, checkpoint_path):
    model = load_llama_from_config(model_name)
    state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    model.load_state_dict(state_dict)
    return model