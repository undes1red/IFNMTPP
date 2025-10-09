uv run synthetic_data_generator.py \
        --dataset_name hawkes_1 \
        --seq_length 64 \
        --train_size 160000 \
        --eva_size 20000 \
        --test_size 20000 \
        --random_seed 32

uv run synthetic_data_generator.py \
        --dataset_name hawkes_2 \
        --seq_length 64 \
        --train_size 160000 \
        --eva_size 20000 \
        --test_size 20000 \
        --random_seed 32

uv run synthetic_data_generator.py \
        --dataset_name poisson \
        --seq_length 64 \
        --train_size 160000 \
        --eva_size 20000 \
        --test_size 20000 \
        --random_seed 32

uv run synthetic_data_generator.py \
        --dataset_name self_correct \
        --seq_length 64 \
        --train_size 160000 \
        --eva_size 20000 \
        --test_size 20000 \
        --random_seed 32

uv run synthetic_data_generator.py \
        --dataset_name stationary_renewal \
        --seq_length 64 \
        --train_size 160000 \
        --eva_size 20000 \
        --test_size 20000 \
        --random_seed 32
