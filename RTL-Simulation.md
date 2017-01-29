
# Как запустить программу на модели процессора микро-БЭСМ

Процессор микро-БЭСМ реализован на языке Verilog.
Такой код еще называют RTL, то есть
[Register Transfer Level](https://ru.wikipedia.org/wiki/%D0%A3%D1%80%D0%BE%D0%B2%D0%B5%D0%BD%D1%8C_%D1%80%D0%B5%D0%B3%D0%B8%D1%81%D1%82%D1%80%D0%BE%D0%B2%D1%8B%D1%85_%D0%BF%D0%B5%D1%80%D0%B5%D0%B4%D0%B0%D1%87)
description. Его можно превратить в файл прошивки для FPGA и загрузить
в реальную микросхему, а можно "промоделировать" - запустить на выполнение
на одном из доступных симуляторов Verilog. Хотя моделирование
происходит заметно медленнее, чем выполнение "в железе", тем не менее
его достаточно для выполнения простых тестов. Кроме того, имеется
возможность получить подробную трассировку всех изменений внутреннего
состояния процессора и памяти, что очень помогает при отладке
схемотехники и системного софта.

## Выбор симулятора

В настоящее время известно два бесплатных симулятора Verilog
коммерческого качества:
  * В состав пакета Altera Quartus Prime Lite входит симулятор Mentor ModelSim Starter Edition.
    При размере проекта больше 10000 строк он выдаёт предупреждение:
    "```Warning: Design size of NNNNN statements exceeds ModelSim Altera Starter recommended capacity.
    Expect performance to be adversely affected```".
    Впрочем, размер кода микро-БЭСМ не превышает этот лимит.
    Скачать можно по ссылке: [ModelSim-Intel FPGA Edition](http://dl.altera.com/?product=modelsim_ae#tabs-2).

  * Пакет Xilinx Vivado Design Suite HL WebPACK включает симулятор Cadence IUS,
    переименованный как Xilinx Vivado Simulator.
    Нет никаких ограничений по размеру проекта, но при компиляции и симуляции
    он сообщает в Xilinx статистическую информацию о Вашем проекте
    (сервис [WebTalk](http://www.xilinx.com/webtalk/)).
    Версия 2016.2 доступна по ссылке: [Vivado HLx 2016.2](https://www.xilinx.com/support/download/index.html/content/xilinx/en/downloadNav/vivado-design-tools/2016-2.html).

Оба варианта включают поддержку языка SystemVerilog. Оба ставятся как на Windows,
так и на Linux. Я обычно предпочитаю Modelsim - у него более вменяемая диагностика ошибок.

Использовать свободные реализации Verilog, такие как Icarus или Verilator - не получится,
так как в них отсутствует поддержка конструкций языка SystemVerilog.

Скачайте и установите один из указанных выше симуляторов.
Скрипты в моих примерах рассчитаны на то, что Altera Quartus находится
в папке ```/opt/Altera/16.0```, а Xilinx Vivado - в папке ```/opt/Xilinx/Vivado/2016.2```.
Если Ваша конфигурация отличается, будет нужно поправить пути в соответствующих
файлах Makefile.

## Загрузка исходных текстов микро-БЭСМ

Исходные тексты процессора и тесты можно скачать командой:

```
git clone https://github.com/besm6/micro-besm.git
```

Собственно RTL-код процессора находится в каталоге micro-besm/rtl.
В файле micro-besm/rtl/testbench.sv лежит основной "испытательный
стенд", позволяющий загрузить в процессор и выполнить произвольный тестовый код.

## Простейший тест

Файл micro-besm/tests/startup/test.hex содержит простейший тест,
программу из двух команд JMP и HLT:

```
# Protection key
41 09 a2

# jmp 0x80900
00060 09 01880900_00000000

# hlt 0x888
00100 09 03FFF888_09000000
```

В файле text.hex каждая строчка данных содержит два шестнадцатеричтных числа.
Первое число задаёт физический адрес слова, второе тег, а третье - 64-битное значение,
которое следует поместить в это слово.

Когда процессор стартует, он начинает выполнение с виртуального адреса 0x80860.
Изначально одна страница с виртуальным адресом 0x80800 отображается на физический адрес 0.
Таким образом, первая выборка происходит по физическому адресу 00060.
Здесь мы помещаем одну команду (в левой части слова) безусловного перехода по адресу 0x80900.
Следующая выборка произойдёт по физ.адресу 0x00100, где находится код команды останова.
Тестбенч должен остановиться с диагностикой "Halted at 80900 with code=888".

По адресу 0x41 мы помещаем "магическое" значение 0xa2.
Это значение будет проверено микропрограммой при старте процессора,
чтобы убедиться, что выполняемый код соответствует версии микропрограммы.

## Запуск на симуляторе Altera Modelsim

Выполните команды:

```
cd micro-besm/tests/cpu/modelsim
make
make run
```

На экране Вы получите [протокол выполнения](RTL-Simulation-modelsim-stdout).

Если Вы работаете под Windows, вместо Makefile можно использовать следующие команды:

```
cd micro-besm/tests/cpu/modelsim
vlib work
vlog -sv -nologo ../../../rtl/cpu.sv ../../../rtl/datapath.sv ../../../rtl/extbus.sv ../../../rtl/am2901.sv ../../../rtl/am2902.sv ../../../rtl/am2904.sv ../../../rtl/am2910.sv ../../../rtl/k1802bb1.sv ../../../rtl/decoder.sv ../../../rtl/arbiter.sv ../../../rtl/shifter.sv ../../../rtl/clz.sv ../../../rtl/i8253.sv ../../../rtl/tmemory.sv ../../../rtl/tracer.sv ../test_cpu.sv
vsim -c -l run.log -do 'run 1ms;quit' testbench +hex=../test.hex +limit=40000 +trace=1
```

## Запуск на симуляторе Xilinx Vivado

Выполните команды:

```
cd micro-besm/tests/cpu/ncsim
make
make run
```

На экране Вы получите [протокол выполнения](RTL-Simulation-xsim-stdout).

Если Вы работаете под Windows, вместо Makefile можно использовать следующие команды:

```
cd micro-besm/tests/cpu/ncsim
xvlog --nolog --sv ../../../rtl/cpu.sv ../../../rtl/datapath.sv ../../../rtl/extbus.sv ../../../rtl/am2901.sv ../../../rtl/am2902.sv ../../../rtl/am2904.sv ../../../rtl/am2910.sv ../../../rtl/k1802bb1.sv ../../../rtl/decoder.sv ../../../rtl/arbiter.sv ../../../rtl/shifter.sv ../../../rtl/clz.sv ../../../rtl/i8253.sv ../../../rtl/tmemory.sv ../../../rtl/tracer.sv ../test_cpu.sv
xelab --nolog testbench
xsim --R --log run.log testbench --testplusarg hex=../test.hex --testplusarg limit=40000 --testplusarg trace=1
```

## Результат выполнения в файле трассировки

В файле output.trace окажется результат трассировки:

```
Load 3 words from ../test.hex
(0) *** Reset
(0)               Write BESM6 = 0
(2) *** Clear reset
(4)               Write RR = xxxXxxxx
(6)               Write PROCN = ff
...
(32936)               Write RR = 03c7f000
(32936)               Write RR[31] = 03c7f000
(32940)               Write Page[514] = 003ff
(32966)               Write PageUsed[0] = 1
(32970)               Memory Load [80841 00041] = 09:00000000000000a2
(32976)               Write A = 0000000003e41000
(32986) *** Poll interrupts = 0000000000000000
(32992)               Write INTR = 0000000000000000
(32996)               Write RR = 03c5f000
(32996) *** Clear interrupts (not implemented yet)
(33010) 80860 00060: 01880900 jmp 80900
(33016)               Write PCCP = fff80860
(33032) 80900 00100: 03fff888 hlt 888
(33042) *** Halted at 80900 with code=888

*** Test PASS

-----  -----
   Elapsed time: 1 seconds
      Simulated: 2 instructions, 16520 micro-instructions
Simulation rate: 1.1 instructions/sec, 9263 micro-instructions/sec
```

Это правильный результат. Вы можете видеть чтение из памяти по адресу 0x41,
затем выборку команды по адресу 0x60, и следом выборку по адресу 0x100.
Так и должно быть: процессор функционирует как ожидается.

Два сообщения по поводу арбитра вызваны тем, что операции опроса и сброса сигналов
прерываний еще не реализованы на настоящий момент.

## Подробная трассировка

Можно включить более подробную трассировку выполнения. Для этого надо в файле Makefile
закомментировать строчку с флагом +trace=1 и открыть строчку с флагом +trace=2:

```
#RUNFLAGS       += +trace=1             # Print instructions
RUNFLAGS        += +trace=2             # Print micro-instructions
```

Снова запустите выполнение командой ```make run```.
[Пример полученного файла output.trace приведён здесь](RTL-Simulation-trace).
Можно наблюдать все детали выполнения микрокода и изменения состояния
всех компонентов процессора.

## Что дальше

Дальше можно помещать в файл test.hex более сложные тестовые программы
и исследовать поведение процессора микро-БЭСМ.
[Краткое описание архитектуры](User-Mode-Architecture)
и более подробная [спецификация процессора](User-Mode-Architecture) доступны.

