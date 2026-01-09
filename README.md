# Synchronous FIFO Verification

This repository contains a parameterized Synchronous FIFO implementation in Verilog and a comprehensive UVM verification environment (using `pyuvm` and `cocotb`).

## Project Structure

*   `fifo.v`: Verilog RTL implementation (Default: Width=8, Depth=16).
*   `tb/`: Python testbench package.
    *   `driver.py`: `FIFODriver` implementation.
    *   `monitor.py`: `FIFOMonitor` implementation.
    *   `env.py`: `FIFOEnv` (connects driver, monitor, scoreboard).
    *   `scoreboard.py`: Behavioral reference model.
    *   `seq.py`: Sequence definitions (`FIFOItem`, `RandomSeq`, `FillSeq`, etc.).
    *   `tests.py`: Original test collection.
    *   `test_fifo.py`: Isolated `FIFOTest` (Randomized).
    *   `test_fill.py`: Isolated `FillEmptyTest`.
    *   `test_throughput.py`: Isolated `FullThroughputTest`.
    *   `__init__.py`: Package initialization.
*   `Makefile`: Build script for Verilator + Cocotb.

## Requirements

*   Verilator
*   Python 3
*   Cocotb
*   pyuvm

## Running Verification

1.  **Run All Tests (Separate Waveforms)**:
    ```bash
    make test_all
    ```
    This will run three tests and generate:
    *   `sim_build/FIFOTest.vcd`
    *   `sim_build/FillEmptyTest.vcd`
    *   `sim_build/FullThroughputTest.vcd`

2.  **Run Default Test**:
    ```bash
    make
    ```

3.  **View Waveforms**:
    ```bash
    gtkwave sim_build/FIFOTest.vcd
    ```
