import os
from huggingface_hub import snapshot_download

# Force the cache directory to be local
script_dir = os.path.dirname(os.path.abspath(__file__))
cache_dir = os.path.join(script_dir, "model_cache")
os.environ["HF_HOME"] = cache_dir

print(f"Downloading Chatterbox to: {cache_dir}")

# Download the main Chatterbox model
snapshot_download(
    repo_id="ResembleAI/chatterbox",
    cache_dir=cache_dir,
    local_dir_use_symlinks=False
)
print("Download complete!")