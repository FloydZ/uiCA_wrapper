# LLVM-MCA-BEGIN mul
vmulps %xmm0, %xmm1, %xmm2
# LLVM-MCA-END mul
# LLVM-MCA-BEGIN add
vhaddps %xmm2, %xmm2, %xmm3
vhaddps %xmm3, %xmm3, %xmm4
# LLVM-MCA-END add
