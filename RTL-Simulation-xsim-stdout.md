Output micro-BESM simulation on Xilinx Vivado.
See [RTL-Simulation] for details.
```
$ cd micro-besm/tests/cpu/ncsim
$ make
/opt/Xilinx/Vivado/2016.2/bin/xvlog --nolog --sv ../../../rtl/cpu.sv ../../../rtl/datapath.sv ../../../rtl/extbus.sv ../../../rtl/am2901.sv ../../../rtl/am2902.sv ../../../rtl/am2904.sv ../../../rtl/am2910.sv ../../../rtl/k1802bb1.sv ../../../rtl/decoder.sv ../../../rtl/arbiter.sv ../../../rtl/shifter.sv ../../../rtl/clz.sv ../../../rtl/i8253.sv ../../../rtl/tmemory.sv ../../../rtl/tracer.sv ../test_cpu.sv
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/cpu.sv" into library work
INFO: [VRFC 10-311] analyzing module cpu
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/datapath.sv" into library work
INFO: [VRFC 10-311] analyzing module datapath
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/extbus.sv" into library work
INFO: [VRFC 10-311] analyzing module extbus
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/am2901.sv" into library work
INFO: [VRFC 10-311] analyzing module am2901
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/am2902.sv" into library work
INFO: [VRFC 10-311] analyzing module am2902
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/am2904.sv" into library work
INFO: [VRFC 10-311] analyzing module am2904
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/am2910.sv" into library work
INFO: [VRFC 10-311] analyzing module am2910
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/k1802bb1.sv" into library work
INFO: [VRFC 10-311] analyzing module k1802bb1
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/decoder.sv" into library work
INFO: [VRFC 10-311] analyzing module decoder
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/arbiter.sv" into library work
INFO: [VRFC 10-311] analyzing module arbiter
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/shifter.sv" into library work
INFO: [VRFC 10-311] analyzing module shifter
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/clz.sv" into library work
INFO: [VRFC 10-311] analyzing module clz
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/i8253.sv" into library work
INFO: [VRFC 10-311] analyzing module i8253
INFO: [VRFC 10-311] analyzing module i8253_counter
INFO: [VRFC 10-311] analyzing module i8253_read
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/tmemory.sv" into library work
INFO: [VRFC 10-311] analyzing module tmemory
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/rtl/tracer.sv" into library work
INFO: [VRFC 10-311] analyzing module tracer
INFO: [VRFC 10-2263] Analyzing SystemVerilog file "/home/vak/Project/Besm-6/micro-besm/tests/cpu/test_cpu.sv" into library work
INFO: [VRFC 10-311] analyzing module testbench
/opt/Xilinx/Vivado/2016.2/bin/xelab --nolog testbench
Vivado Simulator 2016.2
Copyright 1986-1999, 2001-2016 Xilinx, Inc. All Rights Reserved.
Running: /opt/Xilinx/Vivado/2016.2/bin/unwrapped/lnx64.o/xelab --nolog testbench
Multi-threading is on. Using 2 slave threads.
Starting static elaboration
Completed static elaboration
Starting simulation data flow analysis
Completed simulation data flow analysis
Time Resolution for simulation is 1ns
Compiling module work.am2910
Compiling module work.i8253_read
Compiling module work.i8253_counter
Compiling module work.i8253
Compiling module work.am2901
Compiling module work.am2902
Compiling module work.am2904
Compiling module work.datapath
Compiling module work.shifter
Compiling module work.clz
Compiling module work.k1802bb1
Compiling module work.extbus
Compiling module work.arbiter
Compiling module work.decoder
Compiling module work.cpu
Compiling module work.tracer_1
Compiling module work.tmemory
Compiling module work.testbench
Built simulation snapshot work.testbench

****** Webtalk v2016.2 (64-bit)
  **** SW Build 1577090 on Thu Jun  2 16:32:35 MDT 2016
  **** IP Build 1577682 on Fri Jun  3 12:00:54 MDT 2016
    ** Copyright 1986-2016 Xilinx, Inc. All Rights Reserved.

source /home/vak/Project/Besm-6/micro-besm/tests/cpu/ncsim/xsim.dir/work.testbench/webtalk/xsim_webtalk.tcl -notrace
INFO: [Common 17-206] Exiting Webtalk at Sun Nov 20 22:00:26 2016...
$ make run
/opt/Xilinx/Vivado/2016.2/bin/xsim --R --log run.log testbench --testplusarg hex=../test.hex --testplusarg limit=40000	 --testplusarg trace=1

****** xsim v2016.2 (64-bit)
  **** SW Build 1577090 on Thu Jun  2 16:32:35 MDT 2016
  **** IP Build 1577682 on Fri Jun  3 12:00:54 MDT 2016
    ** Copyright 1986-2016 Xilinx, Inc. All Rights Reserved.

source xsim.dir/work.testbench/xsim_script.tcl
# xsim {work.testbench} -testplusarg hex=../test.hex -testplusarg limit=40000 -testplusarg trace=1 -autoloadwcfg -runall
Vivado Simulator 2016.2
Time resolution is 1 ns
run -all

--------------------------------
Load 2 words from ../test.hex.
Generate trace file output.trace
(33028) Unknown state: cpu.opcode=xxxxxxxxxxxxxxxxxxxxxxxxxxxx

----- Fatal Error! -----
$finish called at time : 33029 ns : File "/home/vak/Project/Besm-6/micro-besm/rtl/tracer.sv" Line 141
exit
INFO: [Common 17-206] Exiting xsim at Sun Nov 20 22:00:29 2016...
```
