Machine Code Analyzer
=====================

A small wrapper around [uiCA](https://github.com/andreas-abel/uiCA) and
[llvm-mca](https://llvm.org/docs/CommandGuide/llvm-mca.html) to simply
assemble and analyse instructions.

uiCA
----

`uiCA_wrapper` takes assembler instructions (intel syntax) as a string, not
just assembled binary files, and returns the predicted throughput:
```python
from machine_code_analyzer.uica_wrapper import uiCA_wrapper

test = "l: add rax, rbx; add rbx, rax; dec r15; jnz l"
print(uiCA_wrapper(test, arch="SKL").run())  # 2.0
```

llvm-mca
--------

`LLVM_MCA` runs `llvm-mca` on an assembly file and parses its JSON output:
```python
from machine_code_analyzer import LLVM_MCA

data = LLVM_MCA("file.s").execute()
print(data.summary_view.total_cycles)
print(data.timeline_view.print(data.instructions))
for region in data.regions:  # one per `# LLVM-MCA-BEGIN/END` block
    print(region.name, len(region.instructions))
```

Installation
============

Requirements: Linux, `as` (binutils) and `llvm-mca` (llvm) in your `PATH`.

```bash
git clone --recursive https://github.com/FloydZ/uiCA_wrapper
cd uiCA_wrapper
./build.sh      # builds uiCA, needs network access
pip install .
```

Restrictions
============

Currently, only the throughput is returned by the uiCA wrapper. Everything
else is ignored.

TODO
====

llvm_mca wrapper:
- instruction: add information like throughput, latency. get from another python package
