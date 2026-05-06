import torch

from datasets import load_dataset

dataset_name = "FronkonGames/steam-games-dataset"
ds = load_dataset(dataset_name)

t = torch.tensor([1,2,3])
print(t)
print(ds)