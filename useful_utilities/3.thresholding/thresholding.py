import bz2
import os
import pickle as pkl
import numpy as np

from sklearn.metrics import f1_score, precision_recall_curve, accuracy_score


model_indexes = [1,]
model_name = 'ifn'
# datasets = ['retweet', 'stackoverflow', 'taobao', 'usearthquake']
datasets = ['retweet']
data_roots = 'rare_mark'

freq_marks = {
    'retweet': [0, 1],
    'stackoverflow': [0, 3, 4, 5, 8,],
    'taobao': [16,],
    'usearthquake': [0, 1, 2],
}
        
rare_marks = {
    'retweet': [2,],
    'stackoverflow': [1, 2, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
    'taobao': list(range(16)),
    'usearthquake': [3, 4, 5, 6],
}

for dataset in datasets:
    
    # print(dataset)
    overall_f1 = []
    overall_f1_rare = []
    overall_f1_frequent = []
    
    for model_index in model_indexes:
        # print(dataset)
        training_results_pkl = f'train_mae_e_data_{dataset}.pkl.bz2'
        test_results_pkl = f'test_mae_e_data_{dataset}.pkl.bz2'
        
        training_results_fullpath = os.path.join(data_roots, str(model_index), model_name, training_results_pkl)
        test_results_fullpath = os.path.join(data_roots, str(model_index), model_name, test_results_pkl)
        
        # [dataset_size, 1, seq_len, num_marks]
        f_training = bz2.open(training_results_fullpath)
        training_results = pkl.load(f_training)
        f_training.close()
        
        f_test = bz2.open(test_results_fullpath)
        test_results = pkl.load(f_test)
        f_test.close()
        
        # Train
        # [dataset_size, seq_len, num_events]
        training_results_pm = [item[0] for item in training_results['pm']]
        training_results_pm = np.concatenate(training_results_pm, axis = -2)
        num_events = training_results_pm.shape[-1]
        training_results_events_next = np.concatenate(training_results['events_next'], axis = -1)
        
        # Analysis on the input data and find the base probability.
        values, counts = np.unique_counts(training_results_events_next)
        
        # Test
        # [dataset_size, seq_len, num_events]
        test_results_pm = [item[0] for item in test_results['pm']]
        test_results_pm = np.concatenate(test_results_pm, axis = -2)
        test_results_events_next = np.concatenate(test_results['events_next'], axis = -1)
        num_events = test_results_pm.shape[-1]
        
        if model_name in ['fenn', 'fullynn']:
            test_results_events_next = test_results_events_next[0]
        
        # 1: tune
        base_prob = [0] * num_events
        for value, counts in zip(values, counts):
            base_prob[value] = counts / training_results_events_next.size
        base_prob = np.array(base_prob)
        # In the following code, we should scale.
        training_results_pm = training_results_pm / training_results_pm.sum(axis = -1, keepdims = True)
        test_results_pm = test_results_pm / test_results_pm.sum(axis = -1, keepdims = True)
        
        scaled_training_results_pm = training_results_pm / base_prob
        scaled_test_results_pm = test_results_pm / base_prob
        
        precision = dict()
        recall = dict()
        f1 = dict()
        threshold = []
        # Obtain the weight.
        for i in range(num_events):
            precision[i], recall[i], thresholds = precision_recall_curve((training_results_events_next == i).astype(int), scaled_training_results_pm[:, i])
            f1s = (2 * precision[i] * recall[i]) / (precision[i] + recall[i])
            # Sometimes the wrong prediction will receive the highest score.
            # This will cause the precision and recall hit 0, leading to NaN f1.
            # We definitely should avoid these cases, so we manually set their f1 as 0.
            f1s = np.nan_to_num(f1s)
            ix = np.argmax(f1s)
            f1[i] = f1s[ix]
            threshold.append(thresholds[ix])
        
        # Predict the event.
        shifted_test_results_pm = scaled_test_results_pm - np.array([threshold,])
        pred_marks = shifted_test_results_pm.argmax(axis = -1)
                
        '''
        # micro-f1
        true_zero_one_mark = [item in rare_marks[dataset] for item in test_results_events_next]
        pred_zero_one_mark = [item in rare_marks[dataset] for item in pred_marks]
        rare = f1_score(y_pred = pred_zero_one_mark, y_true = true_zero_one_mark)
        overall_f1_rare.append(rare)
        
        true_zero_one_mark = [item in freq_marks[dataset] for item in test_results_events_next]
        pred_zero_one_mark = [item in freq_marks[dataset] for item in pred_marks]
        freq = f1_score(y_pred = pred_zero_one_mark, y_true = true_zero_one_mark)
        overall_f1_frequent.append(freq)
        
        overall_f1.append(np.sqrt(rare * freq))
        '''
        
        # macro-f1
        f1_ours = f1_score(y_pred = pred_marks, y_true = test_results_events_next, average = None, zero_division = 0.0)
        
        overall_f1.append(f1_ours.mean())
        overall_f1_rare.append(f1_ours[rare_marks[dataset]].mean())
        overall_f1_frequent.append(f1_ours[freq_marks[dataset]].mean())
    
    print(dataset)
    print(f'Overall: mean {np.mean(overall_f1)}, std: {np.std(overall_f1)}')
    print(f'Rare: mean {np.mean(overall_f1_rare)}, std: {np.std(overall_f1_rare)}')
    print(f'Freq: mean {np.mean(overall_f1_frequent)}, std: {np.std(overall_f1_frequent)}')
    
    print('============================')