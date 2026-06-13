import re
import pandas as pd

read_path = r'stand_ori_diff_node/loss_2_400.txt'

with open(read_path, 'r') as f:
    lines = f.readlines()

epoch_list = []
loss_list = []

for line in lines:
    match = re.match(r'Epoch\s+(\d+)/\d+,\s+Loss=([\d\.]+)', line)
    if match:
        epoch = int(match.group(1))
        loss = float(match.group(2))
        epoch_list.append(epoch)
        loss_list.append(loss)

df = pd.DataFrame({'Epoch': epoch_list, 'Loss': loss_list})

df.to_excel('epoch_loss_log.xlsx', index=False)
# print("Saved as epoch_loss_log.xlsx")
