#!/bin/bash
#SBATCH --job-name=tpp-ifnmtpp
#SBATCH --partition=SCT

#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH --qos=normal
#SBATCH --output=R-out_%j.txt
#SBATCH --error=R-err_%j.txt

dataset=usearthquake
n_training_steps=200000
used_batch_size=32
model=ifnmtpp

uv run ../../start.py \
       TPP_evaluate \
       --seed 32 \
       --model_name $model \
       --lr 0.002 \
       --dataloader_name generic \
       --figure_count 10 \
       --test \
       --combine_used_and_current_dataloader_config \
       --resolution 200 \
       --dataset_name $dataset \
       --model_config $dataset/${model}.yml \
       --n_training_steps $n_training_steps \
       --used_dataloader_config $dataset/${model}_dl.yml \
       --dataloader_config $dataset/plot.yml \
       --used_batch_size $used_batch_size \
       --plot_type debug \
       --task_name samples_at_every_point \
       --cuda