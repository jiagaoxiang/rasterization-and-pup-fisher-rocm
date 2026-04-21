#
# Copyright (C) 2023, Inria
# GRAPHDECO research group, https://team.inria.fr/graphdeco
# All rights reserved.
#
# This software is free for non-commercial, research and evaluation use 
# under the terms of the LICENSE.md file.
#
# For inquiries contact  george.drettakis@inria.fr
#

from setuptools import setup
from torch.utils.cpp_extension import CUDAExtension, BuildExtension, ROCM_HOME
import os
import torch

TORCH_MAJOR = int(torch.__version__.split(".")[0])
TORCH_MINOR = int(torch.__version__.split(".")[1])
is_rocm = False
if TORCH_MAJOR > 1 or (TORCH_MAJOR == 1 and TORCH_MINOR >= 5):
    is_rocm = True if ((torch.version.hip is not None) and (ROCM_HOME is not None)) else False

current_dir = os.path.dirname(os.path.abspath(__file__))

if is_rocm:
    print("[INFO] ROCm detected: using committed HIP sources.")
    source_files = [
        "hip_rasterizer/rasterizer_impl.hip",
        "hip_rasterizer/forward.hip",
        "hip_rasterizer/backward.hip",
        "rasterize_points.hip",
        "ext.cpp",
    ]
else:
    print("[INFO] CUDA detected: using CUDA source directly.")
    source_files = [
        "cuda_rasterizer/rasterizer_impl.cu",
        "cuda_rasterizer/forward.cu",
        "cuda_rasterizer/backward.cu",
        "rasterize_points.cu",
        "ext.cpp",
    ]

glm_include_dir = os.path.join(current_dir, "third_party/glm/")

setup(
    name="rasterization_and_pup_fisher",
    packages=['rasterization_and_pup_fisher'],
    ext_modules=[
        CUDAExtension(
            name="rasterization_and_pup_fisher._C",
            sources=source_files,
            extra_compile_args={
                "nvcc": ["-I" + glm_include_dir],
                "cxx": ["-I" + glm_include_dir],
            })
        ],
    cmdclass={
        'build_ext': BuildExtension
    },
    version='1.0.0'
)
