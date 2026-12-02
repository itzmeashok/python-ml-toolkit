import torch

if torch.backends.mps.is_available():
    device = torch.device("mps")
    print(f"Using device: {device}")
    
    x = torch.ones(1, device=device)
    y = x * 2
    print(y)
else:
    print("MPS device not found.")   