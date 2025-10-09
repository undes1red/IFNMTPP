import pandas as pd
import numpy as np
import os, glob, json, yaml, io, math

root = '../../data'
datasets_dir = 'TPP'

root = os.path.join(root, datasets_dir)
datasets = ['stationary_renewal_v2',]


def diff(per_line, prepend = np._NoValue, append = np._NoValue):
    '''
    Avoid potential 0 output.
    '''
    return np.diff(per_line, prepend = prepend, append = append)

for dataset in datasets:
    print(f'Processing {dataset}...')
    dataset_dir = os.path.join(root, dataset)

    # load the property card
    f_property = open(os.path.join(dataset_dir, 'dataset_card.yml'), 'r')
    dataset_card = yaml.safe_load(f_property)
    f_property.close()
    start_time = dataset_card['t_0']
    end_time = dataset_card['T']

    file_name = 'train.json'
    f_data = open(os.path.join(dataset_dir, file_name), 'r')
    dataset_json = json.load(f_data)
    f_data.close()

    df_dataset = pd.DataFrame.from_dict(dataset_json)
    df_dataset.time_seq = df_dataset.time_seq.apply(np.array, dtype = np.float32)
    df_dataset.time_seq = df_dataset.time_seq.apply(diff, prepend = start_time, append = end_time)
    df_dataset.time_seq = df_dataset.time_seq + 1e-30

    list_time_seq = df_dataset.time_seq.tolist()
    time_inteval = np.array([])
    for item in list_time_seq:
        time_inteval = np.concatenate((time_inteval, item[:-1]))
    
    if len(time_inteval[time_inteval < 0]) > 0:
        print(f'Negative Interval in {dataset}!')

    mean = time_inteval.mean()
    std = time_inteval.std()
    
    del time_inteval, df_dataset

    dataset_card['mean'] = mean.item()
    dataset_card['std'] = std.item()

    with io.open(os.path.join(dataset_dir, 'dataset_card.yml'), 'w', encoding = 'utf8') as outfile:
        yaml.dump(dataset_card, outfile, default_flow_style=False, allow_unicode=True)