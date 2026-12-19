#!/usr/bin/env python3
""" main wrapper around uiCA """

import os
import shutil
import subprocess
import sys
import tempfile

# uiCA uses absolute imports (`import xed`, `from instrData...`), so its
# directory must be on the import path.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "deps", "uiCA"))

import uiCA  # noqa: E402  pylint: disable=wrong-import-position
import xed  # noqa: E402  pylint: disable=wrong-import-position
from microArchConfigs import MicroArchConfigs  # noqa: E402  pylint: disable=wrong-import-position


class uiCA_wrapper:  # pylint: disable=invalid-name,too-many-instance-attributes
    """
    Assembles intel-syntax assembly given as a string and analyses it with uiCA.
    """
    ASSEMBLER = "as"

    def __init__(self, input_: str | list[str], arch: str = "SKL"):
        """
        :param input_: assembly (intel syntax) to assemble and analyse,
                       either a string or a list of lines
        :param arch: uiCA micro architecture, e.g. "SKL"
        """
        if arch not in MicroArchConfigs:
            raise ValueError(f"invalid arch: {arch}")
        if isinstance(input_, list):
            input_ = "\n".join(input_)
        self.input = input_
        self.arch = arch
        self.uarch_config = MicroArchConfigs[arch]

        # default config from uiCA
        self.alignment_offset = 0
        self.init_policy = "diff"
        self.no_micro_fusion = False
        self.no_macro_fusion = False
        self.simple_front_end = False
        self.min_iterations = 10
        self.min_cycles = 500
        self.tp_only = False
        self.trace = None
        self.graph = None
        self.dep_graph = None
        self.json = None

        with tempfile.TemporaryDirectory() as tmp:
            asm = os.path.join(tmp, "in.s")
            obj = os.path.join(tmp, "out.o")
            with open(asm, "w", encoding="utf-8") as f:
                f.write(".intel_syntax noprefix\n" + input_ + "\n")
            self.assemble(asm, obj)
            self.disas = xed.disasFile(obj, chip=self.uarch_config.XEDName)

    @staticmethod
    def assemble(input_: str, output: str) -> None:
        """
        assembles `input_` into the object file `output`
        :raises RuntimeError: if the assembler is missing or fails
        """
        if shutil.which(uiCA_wrapper.ASSEMBLER) is None:
            raise RuntimeError(f"assembler `{uiCA_wrapper.ASSEMBLER}` not found")
        p = subprocess.run([uiCA_wrapper.ASSEMBLER, input_, "-o", output],
                           capture_output=True, text=True, check=False)
        if p.returncode != 0:
            raise RuntimeError(f"could not assemble: {p.stderr}")

    def run(self) -> float:
        """
        :return: the predicted throughput in cycles per iteration
        """
        return uiCA.runSimulation(self.disas,
                                  self.uarch_config,
                                  self.alignment_offset,
                                  self.init_policy,
                                  self.no_micro_fusion,
                                  self.no_macro_fusion,
                                  self.simple_front_end,
                                  self.min_iterations,
                                  self.min_cycles,
                                  self.tp_only,
                                  self.trace,
                                  self.graph,
                                  self.dep_graph,
                                  self.json)
