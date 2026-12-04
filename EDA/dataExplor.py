import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data=pd.read_csv("https://drive.google.com/file/d/15XnNFrjxbDQzCvdrGeuBpfjAcwfPkXWz/view?usp=drive_link")

#visulizar linhas e colunas da dataset

print(f"visualizar linhas e colinas da tabela {data.shape}")

#visualizar a descricao precisa da tabela

print(data.describe())
