Micro-BESM, or MKB-8601, or Retro-86 was a table-top computer
of late 80-s, a reimplementation of
[BESM-6 mainframe](https://en.wikipedia.org/wiki/BESM-6) as a project
in the Joint Institute of Nuclear Research in Dubna, Russia.
The processor was implemented using [Am2900 bit slice
chips](https://en.wikipedia.org/wiki/AMD_Am2900).

Here we set the task to reimplement the micro-BESM computer on FPGA,
using the preserved sources of microcode, tests and operating system.

Most of wiki pages in this project is expected to be in Russian.

![Micro-BESM](http://www.mailcom.com/besm6/besm6-tabletop.jpg)

Микро-БЭСМ, она же МКБ-8601, она же Ретро-86 - настольный
компьютер конца 80-х, совместимый по архитектуре с
[ЭВМ БЭСМ-6](https://ru.wikipedia.org/wiki/%D0%91%D0%AD%D0%A1%D0%9C-6).
По форме - куб с ребром 60 см. Он был разработан в Лаборатории
Вычислительной Техники и Автоматизации ОИЯИ в Дубне. Был
способен выполнять все программы оригинальной БЭСМ-6, от теста
АУ/УУ и до фортранного транслятора. Имел собственную ОС,
способную интерпретировать экстракоды ОС Дубна и ОС Диспак.
Система команд включала команды старой Б6 и собственный
оригинальный набор. Процессор был построен на микросхемах
серии K1804 (аналог [Am2900](https://en.wikipedia.org/wiki/AMD_Am2900)).

Здесь мы ставим задачу повторить микро-БЭСМ на современной элементной базе (FPGA),
используя сохранившиеся исходные тексты микрокоманд, тестов и операционной системы.

Документация:
  * [Технический проект процессора-эмулятора "МКБ-8601" (битая ссылка)](http://vak.ru/doku.php/proj/besm/doc-mkb/micro-besm)
  * [Архитектура микро-БЭСМ в режиме пользователя](User-Mode-Architecture), [в режиме БЭСМ-6](BESM6-Mode-Architecture), [в привилегированном режиме](Privileged-Architecture)
  * [Ассемблер микрокода "МикроБ"](Microcode-Assembler)
  * [Кросс-система МКБ-8601: Программный эмулятор](Emulator)
  * [Загрузчик кросс-системы МКБ-8601](Loader)
  * [Архитектурные особенности МКБ-8601, интегральной ЭВМ ряда БЭСМ-6](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-43.pdf)
  * [Логическое моделирование процессора МКБ-8601](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-44.pdf)
  * [Микропрограммное тестирование центрального процессора и памяти в МКБ-8601](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-45.pdf)
  * [Микропрограммная реализация системы команд МКБ-8601](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-46.pdf)
  * [Принципы организации и структура ОС МКБ-8601](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-47.pdf)
  * [Эмуляция операционной системы БЭСМ-6](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-48.pdf)
  * [Организация отладчика и поддержки обменов в пультовом процессоре МКБ-8601](https://github.com/besm6/micro-besm/raw/master/doc/jinr91-49.pdf)

Микросхемы:
  * [Am2901 Four-Bit Bipolar Microprocessor Slice](https://github.com/besm6/micro-besm/raw/master/doc/am2901bc.pdf) (datasheet) - аналог К1804ВС1
  * [Am2904 Status and Shift Control Unit](https://github.com/besm6/micro-besm/raw/master/doc/am2904.pdf) (datasheet) - аналог К1804ВР2
  * [Am2910 Microprogram Controller](https://github.com/besm6/micro-besm/raw/master/doc/am2910.pdf) (datasheet) - аналог К1804ВУ4
  * Советские микросхемы [КР1802ВВ1, К1804ВС1, К1804ВУ4, К1804ВР2](https://github.com/besm6/micro-besm/raw/master/doc/k1804.pdf)

Статьи:
  * [БЭСМ-6: вчера, сегодня… завтра?](http://www.besm6.org/wiki/1990-dubna-retro86) - публикация 1990 года в газете "Дубна" о проекте Ретро-86.
  * [Дела давно минувших дней](http://www.besm6.org/wiki/2016-sapozhnikov) - статья А.П. Сапожникова к 50-летию Лаборатории Вычислительной Техники и Автоматизации ОИЯИ.
  * [Как запустить программу на модели процессора микро-БЭСМ](RTL-Simulation)
