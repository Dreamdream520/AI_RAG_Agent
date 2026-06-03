import numpy as np


# 计算2个向量的点积，2个向量同维度数字乘积之和
def get_dot(vec_a, vec_b):
    if len(vec_a) != len(vec_b):
        raise ValueError("2个向量必须维度数量相同")

    dot_sum = 0
    for a, b in zip(vec_a, vec_b):
        dot_sum += a * b

    return dot_sum


# 计算单个向量的模长，对向量的每个数字求平方再求和再开根号
def get_norm(vec):
    sum_square = 0
    for v in vec:
        sum_square += v * v
    # numpy sqrt函数完成开根号
    return np.sqrt(sum_square)


# 余弦相似度：2个向量的点积除以2个向量模长的乘积
def cosine_similarity(vec_a, vec_b):
    result = get_dot(vec_a, vec_b) / (get_norm(vec_a) * get_norm(vec_b))

    return result


if __name__ == "__main__":
    vec_a = [0.5, 0.5]
    vec_b = [0.7, 0.5]
    print("ab:", cosine_similarity(vec_a, vec_b))
