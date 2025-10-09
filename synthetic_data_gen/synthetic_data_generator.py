# The synthetic data generator bases on Omi's FullyNN project.
# Derives from Omi's code in https://github.com/omitakahiro/NeuralNetworkPointProcess.

import numpy as np
import pandas as pd
import argparse, os

from scipy.stats import lognorm
from scipy.special import erf

######################################################
### homogeneous possion process
######################################################
def generate_poisson(n):
    tau = np.random.exponential(scale = 1, size=n)
    T = tau.cumsum()
    intensity = np.ones_like(T)
    return T, tau, intensity

######################################################
### hawkes process
######################################################
def generate_hawkes1(n):
    [T,LL], intensity = simulate_hawkes(n,0.2,[0.8,0.0],[1.0,20.0])
    score = - LL
    return T, score, intensity

def generate_hawkes2(n):
    [T,LL], intensity = simulate_hawkes(n,0.2,[0.4,0.4],[1.0,20.0])
    score = - LL
    return T, score, intensity

def simulate_hawkes(n,mu,alpha,beta):
    T = []
    LL = []
    Intensity = []
    
    x = 0
    l_trg1 = 0
    l_trg2 = 0
    l_trg_Int1 = 0
    l_trg_Int2 = 0
    mu_Int = 0
    count = 0
    
    while 1:
        l = mu + l_trg1 + l_trg2
        step = np.random.exponential()/l
        x = x + step
        
        l_trg_Int1 += l_trg1 * ( 1 - np.exp(-beta[0]*step) ) / beta[0]
        l_trg_Int2 += l_trg2 * ( 1 - np.exp(-beta[1]*step) ) / beta[1]
        mu_Int += mu * step
        l_trg1 *= np.exp(-beta[0]*step)
        l_trg2 *= np.exp(-beta[1]*step)
        l_next = mu + l_trg1 + l_trg2
        
        if np.random.rand() < l_next/l: #accept
            T.append(x)
            LL.append( np.log(l_next) - l_trg_Int1 - l_trg_Int2 - mu_Int )
            Intensity.append(l_next)
            l_trg1 += alpha[0]*beta[0]
            l_trg2 += alpha[1]*beta[1]
            l_trg_Int1 = 0
            l_trg_Int2 = 0
            mu_Int = 0
            count += 1
            
            if count == n:
                break
        
    return [np.array(T),np.array(LL)], np.array(Intensity)

def simulate_multi_hawkes(n,mu,alpha,beta,head):
    T = head.tolist()
    LL = []

    event_gap = head[1] - head[0]
    x = head[1]
    l_trg1 = 0
    l_trg2 = 0
    l_trg_Int1 = 0
    l_trg_Int2 = 0
    mu_Int = 0
    count = 0
    
    while 1:
        l = mu + l_trg1 + l_trg2
        step = np.random.exponential()/l
        x = x + step
        
        l_trg_Int1 += l_trg1 * ( 1 - np.exp(-beta[0]*(step+event_gap)) ) / beta[0]
        l_trg_Int2 += l_trg2 * ( 1 - np.exp(-beta[1]*step) ) / beta[1]
        mu_Int += mu * step
        l_trg1 *= np.exp(-beta[0]*(step+event_gap))
        l_trg2 *= np.exp(-beta[1]*step)
        l_next = mu + l_trg1 + l_trg2
        
        if np.random.rand() < l_next/l: #accept
            T.append(x)
            LL.append( np.log(l_next) - l_trg_Int1 - l_trg_Int2 - mu_Int )
            l_trg1 += alpha[0]*beta[0]
            l_trg2 += alpha[1]*beta[1]
            l_trg_Int1 = 0
            l_trg_Int2 = 0
            mu_Int = 0
            count += 1
            event_gap = T[-1] - T[-2]
            
            if count == n:
                break
        
    return [np.array(T[-n:]),np.array(LL)]

######################################################
### stationary renewal process
######################################################
def generate_stationary_renewal(n):
    s = np.sqrt(np.log(6*6+1))
    mu = -s*s/2
    tau = lognorm.rvs(s=s,scale=np.exp(mu),size=n)
    lpdf = -lognorm.logpdf(tau,s=s,scale=np.exp(mu))
    T = tau.cumsum()
    
    return T, lpdf

######################################################
### stationary renewal process
######################################################
def generate_stationary_renewal_intensity(n):
    s = np.sqrt(1)
    mu = 0
    tau = lognorm.rvs(s=s,scale=np.exp(mu),size=n)
    lpdf = -lognorm.logpdf(tau,s=s,scale=np.exp(mu))
    T = tau.cumsum()

    # Intensity function calculated by Wolfram Alpha
    Intensity = -0.797885*np.exp(-0.5*(np.log(tau))**2) / (-tau + tau * erf(0.707107 * np.log(tau)))
    
    return T, lpdf, Intensity

######################################################
### self-correcting process
######################################################
def generate_self_correcting(n):
    
    def self_correcting_process(mu,alpha,n):
    
        t, x = 0, 0
        T = []
        log_l = []
        Int_l = []
        Intensity = []
    
        for i in range(n):
            e = np.random.exponential()
            tau = np.log( e*mu/np.exp(x) + 1 )/mu # e = ( np.exp(mu*tau)- 1 )*np.exp(x) /mu
            t = t + tau
            T.append(t)
            x = x + mu*tau
            log_l.append(x)
            Intensity.append(np.exp(x))
            Int_l.append(e)
            x = x - alpha

        return [np.array(T),np.array(log_l),np.array(Int_l)], np.array(Intensity)
    
    [T,log_l,Int_l], intensity = self_correcting_process(1.5,1,n)
    score = -(log_l - Int_l)
    
    return T, score, intensity


dataset_dict = {
    'hawkes_1': generate_hawkes1,
    'hawkes_2': generate_hawkes2,
    'self_correct': generate_self_correcting,
    'stationary_renewal': generate_stationary_renewal_intensity,
    'poisson': generate_poisson,
}

def data_gen(name, dataset, data_size, seq_len, autoregression = False, data_with_event = False):
    data = {'time_seq': [], 'score': [], 'event': [], 'intensity': []}
    if autoregression:
        gen_seq_len = seq_len * 2
    else:
        gen_seq_len = seq_len
    for i in range(data_size):
        if data_with_event:
            '''
            Event distribution is time-aware.
            '''
            time, score, intensity, event = dataset_dict[dataset](gen_seq_len)
            data['time_seq'].append(time.tolist())
            data['score'].append(score.tolist())
            data['intensity'].append(intensity.tolist())
            data['event'].append(event.tolist())
        else:
            '''
            Event distribution is time-agnostic.
            '''
            # data['index'].append(i)
            time, score, intensity = dataset_dict[dataset](gen_seq_len)
            data['time_seq'].append(time.tolist())
            data['score'].append(score.tolist())
            data['intensity'].append(intensity.tolist())
            data['event'].append(event_gen(size = gen_seq_len, time = time))
    
    final = pd.DataFrame.from_dict(data)
    final.to_json(os.path.join('.', opt.dataset_name, name + ('_auto' if autoregression else '') + '.json'))


def event_gen(size, time):    
    return np.random.randint(5, size = size)


def write_yaml(data, yaml_path, yaml_file):
    import io, yaml
    with io.open(os.path.join(yaml_path, yaml_file), 'w', encoding = 'utf8') as outfile:
        yaml.safe_dump(data, outfile, default_flow_style = False, allow_unicode = True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('--dataset_name', type=str, choices=['hawkes_1', 'hawkes_2', 'poisson', 'self_correct', 'stationary_renewal',],
                        help="The distribution of the synthetic temporal point process data.")
    parser.add_argument('--seq_length', type=int, help=" For sequence datasets: it is the length of sequence")
    parser.add_argument('--train_size', type=int, help='The size of training dataset')
    parser.add_argument('--eva_size', type=int, help='The size of evaluation dataset')
    parser.add_argument('--test_size', type=int, help='The size of test dataset')
    parser.add_argument('--random_seed', type=int, help='Random seed.')

    opt = parser.parse_args()

    if not os.path.exists(os.path.join('.', opt.dataset_name)):
        os.mkdir(os.path.join('.', opt.dataset_name))
    
    write_yaml({"num_events": 5}, f'./{opt.dataset_name}', 'dataset_card.yml')
    # Please manually add the following synthetic process parameters into the dataset_card.yml.
    # hawkes_1: a, b, mu
    # hawkes_2: a_1, a_2 b_1, b_2
    # possion: lam
    # self correct: mu, alpha
    # stationary renewal: none

    np.random.seed(opt.random_seed)

    data_gen('train', opt.dataset_name, opt.train_size, opt.seq_length)
    data_gen('evaluate', opt.dataset_name, opt.eva_size, opt.seq_length)
    data_gen('test', opt.dataset_name, opt.test_size, opt.seq_length)