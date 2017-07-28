#!/usr/bin/python
# -*- encoding: utf-8 -*-
#
import sys

# Tables of opcodes and op names
opcode = {}
opname = {}

#
# Replace cyrillic letters with latin.
#
def replace_char(c):
    if c == u"А": return "A"
    if c == u"В": return "B"
    if c == u"Е": return "E"
    if c == u"К": return "K"
    if c == u"М": return "M"
    if c == u"Н": return "H"
    if c == u"О": return "O"
    if c == u"Р": return "P"
    if c == u"С": return "C"
    if c == u"Т": return "T"
    if c == u"У": return "Y"
    if c == u"Х": return "X"
    return c

#
# Process an input line;
# replace cyrillic letters with latin.
#
def convert_encoding(s):
    s = s.strip()
    s = unicode(s, "utf-8")
    s = ''.join(map(replace_char, s))
    s = s.encode("utf-8")
    return s

def load_opcodes(group):
    global opcode, opname
    file = open("/local/Besm-6/micro-besm/microcode/optab.v")
    for line in file.readlines():
        word = line.split()
        if len(word) < 4 or word[2] != "//":
            continue

        g = int(word[0][2:3], 16)
        if g != group:
            continue
        op = int(word[0][4:6], 16)
        name = word[3]
        print "%03o"%op, name
        opcode[name] = op
        opname[op] = name

    file.close()

def internal_name(name):
    if name == "AAX": return "AAXE"
    if name == "AEX": return "AEXE"
    if name == "ARX": return "ARXE"
    if name == "AOX": return "AOXE"
    if name == "APX": return "APXE"
    if name == "AUX": return "AUXE"
    if name == "ACX": return "ACXE"
    if name == "ANX": return "ANXE"
    if name == "ASX": return "ASXE"
    if name == "ASN": return "ASNE"
    if name == "ATI": return "ATIE"
    if name == "ITA": return "ITAE"
    if name[1] == '+':
        return name[:1] + "D" + name[2:]
    if name[1] == '-':
        return name[:1] + "B" + name[2:]
    return name

load_opcodes(4)

# Filter input to output
for line in sys.stdin.readlines():
    line = line.rstrip()
    word = line.split()
    if len(word) > 3 and word[0] == "*" and word[2] == "-":
        name = convert_encoding(word[1])
        iname = internal_name(name)

        if iname in opcode.keys():
            code = opcode[iname]
            #print "===", code
            word[1] = "%s (%03o)" % (name, code)

        word[0] = "  *"
        line = " ".join(word)

    print line
