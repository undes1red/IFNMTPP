import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os
import pandas as pd

from color import cmap

plt.rcParams.update({
    'text.usetex': True,
    'mathtext.fontset': 'cm',
    'font.family': 'STIXGeneral',
    'text.latex.preamble': r"\usepackage{amsmath, times}"
})

root = '../../data'
datasets_dir = 'TPP'
root = os.path.join(root, datasets_dir)
# number of marks
# stackoverflow: 22; retweet: 3; usearthquake: 7; taobao: 17
dataset = 'retweet'
event_type = 3

# load the full dataset
dataset_filenames = ['train.json', 'evaluate.json', 'test.json']
datasets = []
for dataset_filename in dataset_filenames:
    datasets.append(pd.read_json(os.path.join(root, dataset, dataset_filename)))

full_dataset = pd.concat(datasets, ignore_index = True)
events_seqs = full_dataset.event.values

all_events = []
for events_seq in events_seqs:
    all_events += events_seq

dict_all_events = {
    'Mark Types': [f'{idx}' for idx in range(event_type)],
    'The number of samples': [0,] * event_type
}

found_events, event_counts = np.unique(all_events, return_counts = True)
for found_event, event_count in zip(found_events, event_counts):
    dict_all_events['The number of samples'][found_event] = event_count

df_all_events = pd.DataFrame.from_dict(dict_all_events)
df_all_events['Percentage'] = \
        df_all_events['The number of samples'] / df_all_events['The number of samples'].sum()
 
plt.rcParams.update({'font.size': 30, 'figure.figsize': (9, 9)})
fig = plt.figure()
ax = sns.set_palette(cmap, n_colors = event_type)
ax = sns.barplot(x = 'Mark Types', y = 'Percentage', hue = 'Mark Types', data = df_all_events, ax = ax)
if dataset in ['stackoverflow', 'taobao']:
    ax.xaxis.set_tick_params(labelsize = 18)
plt.savefig(os.path.join(f'{dataset}_mark_distribution.pdf'), bbox_inches = "tight")