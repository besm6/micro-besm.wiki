Trace file of micro-BESM simulation. See [RTL-Simulation](RTL-Simulation) for details.
```
Trace file for micro-BESM

(0) *** Reset
(0)               Write HALT = 0
(0)               Write BESM6 = 0
(2) *** Clear reset
(2) xxx: jz       map=PE alud=Q rb=A stopc=YTOM pshf=-64 bra=RG0 ara=RG0
(2)               Write cu.SP = 0
(2)               Write PSHIFT = 000
(4) 000: cjpp 64a map=PE ffcnt=CLREI
(4)               Write RR = xxxXxxxx
(6) 64a: cont 0ce ALU alus=DZ H alud=B rb=MANT dsrc=PROM ydst=PROCN
(6)               Read Const[206] = 001fffffffffffff
(6)               Write alu.MANT = 001fffffffffffff
(6)               Write PROCN = ff
(6)               Write bus.RG3 = 00:xxxxxxxxxxxxxxxx
(8) 64b: cont 0cf ALU alus=DZ H alud=B rb=EXPN dsrc=PROM WRB ydev=ECBTAG
(8)               Read Const[207] = ffe0000000000000
(8)               Write alu.EXPN = ffe0000000000000
(10) 64c: cont 015 alus=DZ func=SUBR H alud=B rb=WR2 ci=CI1 dsrc=PROM ydev=PHYSAD
(10)               Read Const[21] = 0000000000000020
(10)               Write alu.WR2 = ffffffffffffffe0
(10)               Write ARBOPC = 0 (RST)
(12) 64d: push 01f map=PE ALU alus=DZ func=AND H alud=B rb=WR1 ydev=MPMEM WRY IOMP mpadr=FCP
(12)               Write alu.WR1 = 0000000000000000
(12)               Write cu.SP = 1
(12)               Write cu.Cnt = 01f
(12)               Write cu.Stack1 = 64e
(12)               Write FCP = 00
(14) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(14)               Read Const[21] = 0000000000000020
(14)               Write alu.WR2 = 0000000000000000
(14)               Write MODGN = 00
(16) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(16)               Write cu.Cnt = 01e
(16)               Write M0[0] = 00000000
(18) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(18)               Read Const[21] = 0000000000000020
(18)               Write alu.WR2 = 0000000000000020
(18)               Write MODGN = 01
(20) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(20)               Write cu.Cnt = 01d
(20)               Write M0[1] = 00000000
(22) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(22)               Read Const[21] = 0000000000000020
(22)               Write alu.WR2 = 0000000000000040
(22)               Write MODGN = 02
(24) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(24)               Write cu.Cnt = 01c
(24)               Write M0[2] = 00000000
(26) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(26)               Read Const[21] = 0000000000000020
(26)               Write alu.WR2 = 0000000000000060
(26)               Write MODGN = 03
(28) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(28)               Write cu.Cnt = 01b
(28)               Write M0[3] = 00000000
(30) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(30)               Read Const[21] = 0000000000000020
(30)               Write alu.WR2 = 0000000000000080
(30)               Write MODGN = 04
(32) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(32)               Write cu.Cnt = 01a
(32)               Write M0[4] = 00000000
(34) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(34)               Read Const[21] = 0000000000000020
(34)               Write alu.WR2 = 00000000000000a0
(34)               Write MODGN = 05
(36) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(36)               Write cu.Cnt = 019
(36)               Write M0[5] = 00000000
(38) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(38)               Read Const[21] = 0000000000000020
(38)               Write alu.WR2 = 00000000000000c0
(38)               Write MODGN = 06
(40) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(40)               Write cu.Cnt = 018
(40)               Write M0[6] = 00000000
(42) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(42)               Read Const[21] = 0000000000000020
(42)               Write alu.WR2 = 00000000000000e0
(42)               Write MODGN = 07
(44) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(44)               Write cu.Cnt = 017
(44)               Write M0[7] = 00000000
(46) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(46)               Read Const[21] = 0000000000000020
(46)               Write alu.WR2 = 0000000000000100
(46)               Write MODGN = 08
(48) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(48)               Write cu.Cnt = 016
(48)               Write M0[8] = 00000000
(50) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(50)               Read Const[21] = 0000000000000020
(50)               Write alu.WR2 = 0000000000000120
(50)               Write MODGN = 09
(52) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(52)               Write cu.Cnt = 015
(52)               Write M0[9] = 00000000
(54) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(54)               Read Const[21] = 0000000000000020
(54)               Write alu.WR2 = 0000000000000140
(54)               Write MODGN = 0a
(56) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(56)               Write cu.Cnt = 014
(56)               Write M0[10] = 00000000
(58) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(58)               Read Const[21] = 0000000000000020
(58)               Write alu.WR2 = 0000000000000160
(58)               Write MODGN = 0b
(60) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(60)               Write cu.Cnt = 013
(60)               Write M0[11] = 00000000
(62) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(62)               Read Const[21] = 0000000000000020
(62)               Write alu.WR2 = 0000000000000180
(62)               Write MODGN = 0c
(64) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(64)               Write cu.Cnt = 012
(64)               Write M0[12] = 00000000
(66) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(66)               Read Const[21] = 0000000000000020
(66)               Write alu.WR2 = 00000000000001a0
(66)               Write MODGN = 0d
(68) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(68)               Write cu.Cnt = 011
(68)               Write M0[13] = 00000000
(70) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(70)               Read Const[21] = 0000000000000020
(70)               Write alu.WR2 = 00000000000001c0
(70)               Write MODGN = 0e
(72) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(72)               Write cu.Cnt = 010
(72)               Write M0[14] = 00000000
(74) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(74)               Read Const[21] = 0000000000000020
(74)               Write alu.WR2 = 00000000000001e0
(74)               Write MODGN = 0f
(76) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(76)               Write cu.Cnt = 00f
(76)               Write M0[15] = 00000000
(78) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(78)               Read Const[21] = 0000000000000020
(78)               Write alu.WR2 = 0000000000000200
(78)               Write MODGN = 10
(80) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(80)               Write cu.Cnt = 00e
(80)               Write M0[16] = 00000000
(82) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(82)               Read Const[21] = 0000000000000020
(82)               Write alu.WR2 = 0000000000000220
(82)               Write MODGN = 11
(84) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(84)               Write cu.Cnt = 00d
(84)               Write M0[17] = 00000000
(86) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(86)               Read Const[21] = 0000000000000020
(86)               Write alu.WR2 = 0000000000000240
(86)               Write MODGN = 12
(88) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(88)               Write cu.Cnt = 00c
(88)               Write M0[18] = 00000000
(90) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(90)               Read Const[21] = 0000000000000020
(90)               Write alu.WR2 = 0000000000000260
(90)               Write MODGN = 13
(92) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(92)               Write cu.Cnt = 00b
(92)               Write M0[19] = 00000000
(94) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(94)               Read Const[21] = 0000000000000020
(94)               Write alu.WR2 = 0000000000000280
(94)               Write MODGN = 14
(96) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(96)               Write cu.Cnt = 00a
(96)               Write M0[20] = 00000000
(98) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(98)               Read Const[21] = 0000000000000020
(98)               Write alu.WR2 = 00000000000002a0
(98)               Write MODGN = 15
(100) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(100)               Write cu.Cnt = 009
(100)               Write M0[21] = 00000000
(102) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(102)               Read Const[21] = 0000000000000020
(102)               Write alu.WR2 = 00000000000002c0
(102)               Write MODGN = 16
(104) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(104)               Write cu.Cnt = 008
(104)               Write M0[22] = 00000000
(106) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(106)               Read Const[21] = 0000000000000020
(106)               Write alu.WR2 = 00000000000002e0
(106)               Write MODGN = 17
(108) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(108)               Write cu.Cnt = 007
(108)               Write M0[23] = 00000000
(110) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(110)               Read Const[21] = 0000000000000020
(110)               Write alu.WR2 = 0000000000000300
(110)               Write MODGN = 18
(112) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(112)               Write cu.Cnt = 006
(112)               Write M0[24] = 00000000
(114) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(114)               Read Const[21] = 0000000000000020
(114)               Write alu.WR2 = 0000000000000320
(114)               Write MODGN = 19
(116) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(116)               Write cu.Cnt = 005
(116)               Write M0[25] = 00000000
(118) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(118)               Read Const[21] = 0000000000000020
(118)               Write alu.WR2 = 0000000000000340
(118)               Write MODGN = 1a
(120) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(120)               Write cu.Cnt = 004
(120)               Write M0[26] = 00000000
(122) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(122)               Read Const[21] = 0000000000000020
(122)               Write alu.WR2 = 0000000000000360
(122)               Write MODGN = 1b
(124) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(124)               Write cu.Cnt = 003
(124)               Write M0[27] = 00000000
(126) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(126)               Read Const[21] = 0000000000000020
(126)               Write alu.WR2 = 0000000000000380
(126)               Write MODGN = 1c
(128) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(128)               Write cu.Cnt = 002
(128)               Write M0[28] = 00000000
(130) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(130)               Read Const[21] = 0000000000000020
(130)               Write alu.WR2 = 00000000000003a0
(130)               Write MODGN = 1d
(132) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(132)               Write cu.Cnt = 001
(132)               Write M0[29] = 00000000
(134) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(134)               Read Const[21] = 0000000000000020
(134)               Write alu.WR2 = 00000000000003c0
(134)               Write MODGN = 1e
(136) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(136)               Write cu.Cnt = 000
(136)               Write M0[30] = 00000000
(138) 64e: cont 015 ALU alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ydst=MODGN
(138)               Read Const[21] = 0000000000000020
(138)               Write alu.WR2 = 00000000000003e0
(138)               Write MODGN = 1f
(140) 64f: rfct     ALU alus=ZA ra=WR1 CSM mnsa=MP modnm=M0 WEM
(140)               Write cu.SP = 0
(140)               Write M0[31] = 00000000
(142) 650: cont 078 alus=DZ H alud=B rb=WR1 dsrc=PROM
(142)               Read Const[120] = 0000000000000014
(142)               Write alu.WR1 = 0000000000000014
(144) 651: cont 06a ALU alus=DA ra=WR1 func=SUBR H alud=B rb=WR1 ci=CI1 dsrc=PROM ydst=ARBOPC CEN
(144)               Read Const[106] = 0000000000000005
(144)               Write alu.WR1 = 000000000000000f
(144)               Write alu.uSR = 0010
(144)               Write ARBOPC = f (BIRD)
(146) 652: push 3ff map=PE ALU alus=DZ func=AND H alud=B rb=WR2 ydst=PHYSPG
(146)               Write alu.WR2 = 0000000000000000
(146)               Write cu.SP = 1
(146)               Write cu.Cnt = 3ff
(146)               Write cu.Stack1 = 653
(146)               Write PHYSPG = 000
(148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(148)               Read Const[1] = 0000000000000000
(148)               Write UREG = 00000000
(148)               Write PageReprio[0] = 0
(150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(150)               Read Const[103] = 0000000000000001
(150)               Write STOPM0 = 1
(152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(152)               Read Const[103] = 0000000000000001
(152)               Write STOPM1 = 1
(154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(154)               Read Const[26] = 0000000000000400
(154)               Write alu.WR2 = 0000000000000401
(154)               Write cu.Cnt = 3fe
(154)               Write PHYSPG = 001
(156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(156)               Read Const[1] = 0000000000000000
(156)               Write UREG = 00000401
(156)               Write PageReprio[1] = 0
(158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(158)               Read Const[103] = 0000000000000001
(160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(160)               Read Const[103] = 0000000000000001
(162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(162)               Read Const[26] = 0000000000000400
(162)               Write alu.WR2 = 0000000000000802
(162)               Write cu.Cnt = 3fd
(162)               Write PHYSPG = 002
(164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(164)               Read Const[1] = 0000000000000000
(164)               Write UREG = 00000802
(164)               Write PageReprio[2] = 0
(166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(166)               Read Const[103] = 0000000000000001
(168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(168)               Read Const[103] = 0000000000000001
(170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(170)               Read Const[26] = 0000000000000400
(170)               Write alu.WR2 = 0000000000000c03
(170)               Write cu.Cnt = 3fc
(170)               Write PHYSPG = 003
(172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(172)               Read Const[1] = 0000000000000000
(172)               Write UREG = 00000c03
(172)               Write PageReprio[3] = 0
(174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(174)               Read Const[103] = 0000000000000001
(176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(176)               Read Const[103] = 0000000000000001
(178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(178)               Read Const[26] = 0000000000000400
(178)               Write alu.WR2 = 0000000000001004
(178)               Write cu.Cnt = 3fb
(178)               Write PHYSPG = 004
(180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(180)               Read Const[1] = 0000000000000000
(180)               Write UREG = 00001004
(180)               Write PageReprio[4] = 0
(182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(182)               Read Const[103] = 0000000000000001
(184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(184)               Read Const[103] = 0000000000000001
(186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(186)               Read Const[26] = 0000000000000400
(186)               Write alu.WR2 = 0000000000001405
(186)               Write cu.Cnt = 3fa
(186)               Write PHYSPG = 005
(188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(188)               Read Const[1] = 0000000000000000
(188)               Write UREG = 00001405
(188)               Write PageReprio[5] = 0
(190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(190)               Read Const[103] = 0000000000000001
(192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(192)               Read Const[103] = 0000000000000001
(194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(194)               Read Const[26] = 0000000000000400
(194)               Write alu.WR2 = 0000000000001806
(194)               Write cu.Cnt = 3f9
(194)               Write PHYSPG = 006
(196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(196)               Read Const[1] = 0000000000000000
(196)               Write UREG = 00001806
(196)               Write PageReprio[6] = 0
(198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(198)               Read Const[103] = 0000000000000001
(200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(200)               Read Const[103] = 0000000000000001
(202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(202)               Read Const[26] = 0000000000000400
(202)               Write alu.WR2 = 0000000000001c07
(202)               Write cu.Cnt = 3f8
(202)               Write PHYSPG = 007
(204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(204)               Read Const[1] = 0000000000000000
(204)               Write UREG = 00001c07
(204)               Write PageReprio[7] = 0
(206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(206)               Read Const[103] = 0000000000000001
(208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(208)               Read Const[103] = 0000000000000001
(210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(210)               Read Const[26] = 0000000000000400
(210)               Write alu.WR2 = 0000000000002008
(210)               Write cu.Cnt = 3f7
(210)               Write PHYSPG = 008
(212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(212)               Read Const[1] = 0000000000000000
(212)               Write UREG = 00002008
(212)               Write PageReprio[8] = 0
(214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(214)               Read Const[103] = 0000000000000001
(216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(216)               Read Const[103] = 0000000000000001
(218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(218)               Read Const[26] = 0000000000000400
(218)               Write alu.WR2 = 0000000000002409
(218)               Write cu.Cnt = 3f6
(218)               Write PHYSPG = 009
(220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(220)               Read Const[1] = 0000000000000000
(220)               Write UREG = 00002409
(220)               Write PageReprio[9] = 0
(222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(222)               Read Const[103] = 0000000000000001
(224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(224)               Read Const[103] = 0000000000000001
(226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(226)               Read Const[26] = 0000000000000400
(226)               Write alu.WR2 = 000000000000280a
(226)               Write cu.Cnt = 3f5
(226)               Write PHYSPG = 00a
(228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(228)               Read Const[1] = 0000000000000000
(228)               Write UREG = 0000280a
(228)               Write PageReprio[10] = 0
(230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(230)               Read Const[103] = 0000000000000001
(232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(232)               Read Const[103] = 0000000000000001
(234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(234)               Read Const[26] = 0000000000000400
(234)               Write alu.WR2 = 0000000000002c0b
(234)               Write cu.Cnt = 3f4
(234)               Write PHYSPG = 00b
(236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(236)               Read Const[1] = 0000000000000000
(236)               Write UREG = 00002c0b
(236)               Write PageReprio[11] = 0
(238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(238)               Read Const[103] = 0000000000000001
(240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(240)               Read Const[103] = 0000000000000001
(242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(242)               Read Const[26] = 0000000000000400
(242)               Write alu.WR2 = 000000000000300c
(242)               Write cu.Cnt = 3f3
(242)               Write PHYSPG = 00c
(244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(244)               Read Const[1] = 0000000000000000
(244)               Write UREG = 0000300c
(244)               Write PageReprio[12] = 0
(246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(246)               Read Const[103] = 0000000000000001
(248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(248)               Read Const[103] = 0000000000000001
(250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(250)               Read Const[26] = 0000000000000400
(250)               Write alu.WR2 = 000000000000340d
(250)               Write cu.Cnt = 3f2
(250)               Write PHYSPG = 00d
(252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(252)               Read Const[1] = 0000000000000000
(252)               Write UREG = 0000340d
(252)               Write PageReprio[13] = 0
(254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(254)               Read Const[103] = 0000000000000001
(256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(256)               Read Const[103] = 0000000000000001
(258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(258)               Read Const[26] = 0000000000000400
(258)               Write alu.WR2 = 000000000000380e
(258)               Write cu.Cnt = 3f1
(258)               Write PHYSPG = 00e
(260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(260)               Read Const[1] = 0000000000000000
(260)               Write UREG = 0000380e
(260)               Write PageReprio[14] = 0
(262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(262)               Read Const[103] = 0000000000000001
(264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(264)               Read Const[103] = 0000000000000001
(266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(266)               Read Const[26] = 0000000000000400
(266)               Write alu.WR2 = 0000000000003c0f
(266)               Write cu.Cnt = 3f0
(266)               Write PHYSPG = 00f
(268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(268)               Read Const[1] = 0000000000000000
(268)               Write UREG = 00003c0f
(268)               Write PageReprio[15] = 0
(270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(270)               Read Const[103] = 0000000000000001
(272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(272)               Read Const[103] = 0000000000000001
(274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(274)               Read Const[26] = 0000000000000400
(274)               Write alu.WR2 = 0000000000004010
(274)               Write cu.Cnt = 3ef
(274)               Write PHYSPG = 010
(276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(276)               Read Const[1] = 0000000000000000
(276)               Write UREG = 00004010
(276)               Write PageReprio[16] = 0
(278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(278)               Read Const[103] = 0000000000000001
(280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(280)               Read Const[103] = 0000000000000001
(282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(282)               Read Const[26] = 0000000000000400
(282)               Write alu.WR2 = 0000000000004411
(282)               Write cu.Cnt = 3ee
(282)               Write PHYSPG = 011
(284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(284)               Read Const[1] = 0000000000000000
(284)               Write UREG = 00004411
(284)               Write PageReprio[17] = 0
(286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(286)               Read Const[103] = 0000000000000001
(288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(288)               Read Const[103] = 0000000000000001
(290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(290)               Read Const[26] = 0000000000000400
(290)               Write alu.WR2 = 0000000000004812
(290)               Write cu.Cnt = 3ed
(290)               Write PHYSPG = 012
(292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(292)               Read Const[1] = 0000000000000000
(292)               Write UREG = 00004812
(292)               Write PageReprio[18] = 0
(294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(294)               Read Const[103] = 0000000000000001
(296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(296)               Read Const[103] = 0000000000000001
(298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(298)               Read Const[26] = 0000000000000400
(298)               Write alu.WR2 = 0000000000004c13
(298)               Write cu.Cnt = 3ec
(298)               Write PHYSPG = 013
(300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(300)               Read Const[1] = 0000000000000000
(300)               Write UREG = 00004c13
(300)               Write PageReprio[19] = 0
(302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(302)               Read Const[103] = 0000000000000001
(304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(304)               Read Const[103] = 0000000000000001
(306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(306)               Read Const[26] = 0000000000000400
(306)               Write alu.WR2 = 0000000000005014
(306)               Write cu.Cnt = 3eb
(306)               Write PHYSPG = 014
(308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(308)               Read Const[1] = 0000000000000000
(308)               Write UREG = 00005014
(308)               Write PageReprio[20] = 0
(310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(310)               Read Const[103] = 0000000000000001
(312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(312)               Read Const[103] = 0000000000000001
(314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(314)               Read Const[26] = 0000000000000400
(314)               Write alu.WR2 = 0000000000005415
(314)               Write cu.Cnt = 3ea
(314)               Write PHYSPG = 015
(316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(316)               Read Const[1] = 0000000000000000
(316)               Write UREG = 00005415
(316)               Write PageReprio[21] = 0
(318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(318)               Read Const[103] = 0000000000000001
(320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(320)               Read Const[103] = 0000000000000001
(322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(322)               Read Const[26] = 0000000000000400
(322)               Write alu.WR2 = 0000000000005816
(322)               Write cu.Cnt = 3e9
(322)               Write PHYSPG = 016
(324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(324)               Read Const[1] = 0000000000000000
(324)               Write UREG = 00005816
(324)               Write PageReprio[22] = 0
(326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(326)               Read Const[103] = 0000000000000001
(328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(328)               Read Const[103] = 0000000000000001
(330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(330)               Read Const[26] = 0000000000000400
(330)               Write alu.WR2 = 0000000000005c17
(330)               Write cu.Cnt = 3e8
(330)               Write PHYSPG = 017
(332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(332)               Read Const[1] = 0000000000000000
(332)               Write UREG = 00005c17
(332)               Write PageReprio[23] = 0
(334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(334)               Read Const[103] = 0000000000000001
(336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(336)               Read Const[103] = 0000000000000001
(338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(338)               Read Const[26] = 0000000000000400
(338)               Write alu.WR2 = 0000000000006018
(338)               Write cu.Cnt = 3e7
(338)               Write PHYSPG = 018
(340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(340)               Read Const[1] = 0000000000000000
(340)               Write UREG = 00006018
(340)               Write PageReprio[24] = 0
(342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(342)               Read Const[103] = 0000000000000001
(344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(344)               Read Const[103] = 0000000000000001
(346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(346)               Read Const[26] = 0000000000000400
(346)               Write alu.WR2 = 0000000000006419
(346)               Write cu.Cnt = 3e6
(346)               Write PHYSPG = 019
(348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(348)               Read Const[1] = 0000000000000000
(348)               Write UREG = 00006419
(348)               Write PageReprio[25] = 0
(350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(350)               Read Const[103] = 0000000000000001
(352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(352)               Read Const[103] = 0000000000000001
(354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(354)               Read Const[26] = 0000000000000400
(354)               Write alu.WR2 = 000000000000681a
(354)               Write cu.Cnt = 3e5
(354)               Write PHYSPG = 01a
(356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(356)               Read Const[1] = 0000000000000000
(356)               Write UREG = 0000681a
(356)               Write PageReprio[26] = 0
(358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(358)               Read Const[103] = 0000000000000001
(360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(360)               Read Const[103] = 0000000000000001
(362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(362)               Read Const[26] = 0000000000000400
(362)               Write alu.WR2 = 0000000000006c1b
(362)               Write cu.Cnt = 3e4
(362)               Write PHYSPG = 01b
(364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(364)               Read Const[1] = 0000000000000000
(364)               Write UREG = 00006c1b
(364)               Write PageReprio[27] = 0
(366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(366)               Read Const[103] = 0000000000000001
(368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(368)               Read Const[103] = 0000000000000001
(370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(370)               Read Const[26] = 0000000000000400
(370)               Write alu.WR2 = 000000000000701c
(370)               Write cu.Cnt = 3e3
(370)               Write PHYSPG = 01c
(372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(372)               Read Const[1] = 0000000000000000
(372)               Write UREG = 0000701c
(372)               Write PageReprio[28] = 0
(374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(374)               Read Const[103] = 0000000000000001
(376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(376)               Read Const[103] = 0000000000000001
(378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(378)               Read Const[26] = 0000000000000400
(378)               Write alu.WR2 = 000000000000741d
(378)               Write cu.Cnt = 3e2
(378)               Write PHYSPG = 01d
(380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(380)               Read Const[1] = 0000000000000000
(380)               Write UREG = 0000741d
(380)               Write PageReprio[29] = 0
(382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(382)               Read Const[103] = 0000000000000001
(384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(384)               Read Const[103] = 0000000000000001
(386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(386)               Read Const[26] = 0000000000000400
(386)               Write alu.WR2 = 000000000000781e
(386)               Write cu.Cnt = 3e1
(386)               Write PHYSPG = 01e
(388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(388)               Read Const[1] = 0000000000000000
(388)               Write UREG = 0000781e
(388)               Write PageReprio[30] = 0
(390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(390)               Read Const[103] = 0000000000000001
(392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(392)               Read Const[103] = 0000000000000001
(394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(394)               Read Const[26] = 0000000000000400
(394)               Write alu.WR2 = 0000000000007c1f
(394)               Write cu.Cnt = 3e0
(394)               Write PHYSPG = 01f
(396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(396)               Read Const[1] = 0000000000000000
(396)               Write UREG = 00007c1f
(396)               Write PageReprio[31] = 0
(398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(398)               Read Const[103] = 0000000000000001
(400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(400)               Read Const[103] = 0000000000000001
(402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(402)               Read Const[26] = 0000000000000400
(402)               Write alu.WR2 = 0000000000008020
(402)               Write cu.Cnt = 3df
(402)               Write PHYSPG = 020
(404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(404)               Read Const[1] = 0000000000000000
(404)               Write UREG = 00008020
(404)               Write PageReprio[32] = 0
(406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(406)               Read Const[103] = 0000000000000001
(408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(408)               Read Const[103] = 0000000000000001
(410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(410)               Read Const[26] = 0000000000000400
(410)               Write alu.WR2 = 0000000000008421
(410)               Write cu.Cnt = 3de
(410)               Write PHYSPG = 021
(412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(412)               Read Const[1] = 0000000000000000
(412)               Write UREG = 00008421
(412)               Write PageReprio[33] = 0
(414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(414)               Read Const[103] = 0000000000000001
(416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(416)               Read Const[103] = 0000000000000001
(418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(418)               Read Const[26] = 0000000000000400
(418)               Write alu.WR2 = 0000000000008822
(418)               Write cu.Cnt = 3dd
(418)               Write PHYSPG = 022
(420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(420)               Read Const[1] = 0000000000000000
(420)               Write UREG = 00008822
(420)               Write PageReprio[34] = 0
(422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(422)               Read Const[103] = 0000000000000001
(424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(424)               Read Const[103] = 0000000000000001
(426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(426)               Read Const[26] = 0000000000000400
(426)               Write alu.WR2 = 0000000000008c23
(426)               Write cu.Cnt = 3dc
(426)               Write PHYSPG = 023
(428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(428)               Read Const[1] = 0000000000000000
(428)               Write UREG = 00008c23
(428)               Write PageReprio[35] = 0
(430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(430)               Read Const[103] = 0000000000000001
(432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(432)               Read Const[103] = 0000000000000001
(434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(434)               Read Const[26] = 0000000000000400
(434)               Write alu.WR2 = 0000000000009024
(434)               Write cu.Cnt = 3db
(434)               Write PHYSPG = 024
(436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(436)               Read Const[1] = 0000000000000000
(436)               Write UREG = 00009024
(436)               Write PageReprio[36] = 0
(438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(438)               Read Const[103] = 0000000000000001
(440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(440)               Read Const[103] = 0000000000000001
(442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(442)               Read Const[26] = 0000000000000400
(442)               Write alu.WR2 = 0000000000009425
(442)               Write cu.Cnt = 3da
(442)               Write PHYSPG = 025
(444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(444)               Read Const[1] = 0000000000000000
(444)               Write UREG = 00009425
(444)               Write PageReprio[37] = 0
(446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(446)               Read Const[103] = 0000000000000001
(448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(448)               Read Const[103] = 0000000000000001
(450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(450)               Read Const[26] = 0000000000000400
(450)               Write alu.WR2 = 0000000000009826
(450)               Write cu.Cnt = 3d9
(450)               Write PHYSPG = 026
(452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(452)               Read Const[1] = 0000000000000000
(452)               Write UREG = 00009826
(452)               Write PageReprio[38] = 0
(454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(454)               Read Const[103] = 0000000000000001
(456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(456)               Read Const[103] = 0000000000000001
(458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(458)               Read Const[26] = 0000000000000400
(458)               Write alu.WR2 = 0000000000009c27
(458)               Write cu.Cnt = 3d8
(458)               Write PHYSPG = 027
(460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(460)               Read Const[1] = 0000000000000000
(460)               Write UREG = 00009c27
(460)               Write PageReprio[39] = 0
(462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(462)               Read Const[103] = 0000000000000001
(464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(464)               Read Const[103] = 0000000000000001
(466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(466)               Read Const[26] = 0000000000000400
(466)               Write alu.WR2 = 000000000000a028
(466)               Write cu.Cnt = 3d7
(466)               Write PHYSPG = 028
(468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(468)               Read Const[1] = 0000000000000000
(468)               Write UREG = 0000a028
(468)               Write PageReprio[40] = 0
(470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(470)               Read Const[103] = 0000000000000001
(472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(472)               Read Const[103] = 0000000000000001
(474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(474)               Read Const[26] = 0000000000000400
(474)               Write alu.WR2 = 000000000000a429
(474)               Write cu.Cnt = 3d6
(474)               Write PHYSPG = 029
(476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(476)               Read Const[1] = 0000000000000000
(476)               Write UREG = 0000a429
(476)               Write PageReprio[41] = 0
(478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(478)               Read Const[103] = 0000000000000001
(480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(480)               Read Const[103] = 0000000000000001
(482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(482)               Read Const[26] = 0000000000000400
(482)               Write alu.WR2 = 000000000000a82a
(482)               Write cu.Cnt = 3d5
(482)               Write PHYSPG = 02a
(484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(484)               Read Const[1] = 0000000000000000
(484)               Write UREG = 0000a82a
(484)               Write PageReprio[42] = 0
(486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(486)               Read Const[103] = 0000000000000001
(488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(488)               Read Const[103] = 0000000000000001
(490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(490)               Read Const[26] = 0000000000000400
(490)               Write alu.WR2 = 000000000000ac2b
(490)               Write cu.Cnt = 3d4
(490)               Write PHYSPG = 02b
(492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(492)               Read Const[1] = 0000000000000000
(492)               Write UREG = 0000ac2b
(492)               Write PageReprio[43] = 0
(494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(494)               Read Const[103] = 0000000000000001
(496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(496)               Read Const[103] = 0000000000000001
(498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(498)               Read Const[26] = 0000000000000400
(498)               Write alu.WR2 = 000000000000b02c
(498)               Write cu.Cnt = 3d3
(498)               Write PHYSPG = 02c
(500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(500)               Read Const[1] = 0000000000000000
(500)               Write UREG = 0000b02c
(500)               Write PageReprio[44] = 0
(502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(502)               Read Const[103] = 0000000000000001
(504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(504)               Read Const[103] = 0000000000000001
(506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(506)               Read Const[26] = 0000000000000400
(506)               Write alu.WR2 = 000000000000b42d
(506)               Write cu.Cnt = 3d2
(506)               Write PHYSPG = 02d
(508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(508)               Read Const[1] = 0000000000000000
(508)               Write UREG = 0000b42d
(508)               Write PageReprio[45] = 0
(510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(510)               Read Const[103] = 0000000000000001
(512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(512)               Read Const[103] = 0000000000000001
(514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(514)               Read Const[26] = 0000000000000400
(514)               Write alu.WR2 = 000000000000b82e
(514)               Write cu.Cnt = 3d1
(514)               Write PHYSPG = 02e
(516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(516)               Read Const[1] = 0000000000000000
(516)               Write UREG = 0000b82e
(516)               Write PageReprio[46] = 0
(518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(518)               Read Const[103] = 0000000000000001
(520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(520)               Read Const[103] = 0000000000000001
(522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(522)               Read Const[26] = 0000000000000400
(522)               Write alu.WR2 = 000000000000bc2f
(522)               Write cu.Cnt = 3d0
(522)               Write PHYSPG = 02f
(524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(524)               Read Const[1] = 0000000000000000
(524)               Write UREG = 0000bc2f
(524)               Write PageReprio[47] = 0
(526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(526)               Read Const[103] = 0000000000000001
(528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(528)               Read Const[103] = 0000000000000001
(530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(530)               Read Const[26] = 0000000000000400
(530)               Write alu.WR2 = 000000000000c030
(530)               Write cu.Cnt = 3cf
(530)               Write PHYSPG = 030
(532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(532)               Read Const[1] = 0000000000000000
(532)               Write UREG = 0000c030
(532)               Write PageReprio[48] = 0
(534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(534)               Read Const[103] = 0000000000000001
(536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(536)               Read Const[103] = 0000000000000001
(538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(538)               Read Const[26] = 0000000000000400
(538)               Write alu.WR2 = 000000000000c431
(538)               Write cu.Cnt = 3ce
(538)               Write PHYSPG = 031
(540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(540)               Read Const[1] = 0000000000000000
(540)               Write UREG = 0000c431
(540)               Write PageReprio[49] = 0
(542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(542)               Read Const[103] = 0000000000000001
(544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(544)               Read Const[103] = 0000000000000001
(546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(546)               Read Const[26] = 0000000000000400
(546)               Write alu.WR2 = 000000000000c832
(546)               Write cu.Cnt = 3cd
(546)               Write PHYSPG = 032
(548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(548)               Read Const[1] = 0000000000000000
(548)               Write UREG = 0000c832
(548)               Write PageReprio[50] = 0
(550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(550)               Read Const[103] = 0000000000000001
(552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(552)               Read Const[103] = 0000000000000001
(554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(554)               Read Const[26] = 0000000000000400
(554)               Write alu.WR2 = 000000000000cc33
(554)               Write cu.Cnt = 3cc
(554)               Write PHYSPG = 033
(556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(556)               Read Const[1] = 0000000000000000
(556)               Write UREG = 0000cc33
(556)               Write PageReprio[51] = 0
(558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(558)               Read Const[103] = 0000000000000001
(560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(560)               Read Const[103] = 0000000000000001
(562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(562)               Read Const[26] = 0000000000000400
(562)               Write alu.WR2 = 000000000000d034
(562)               Write cu.Cnt = 3cb
(562)               Write PHYSPG = 034
(564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(564)               Read Const[1] = 0000000000000000
(564)               Write UREG = 0000d034
(564)               Write PageReprio[52] = 0
(566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(566)               Read Const[103] = 0000000000000001
(568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(568)               Read Const[103] = 0000000000000001
(570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(570)               Read Const[26] = 0000000000000400
(570)               Write alu.WR2 = 000000000000d435
(570)               Write cu.Cnt = 3ca
(570)               Write PHYSPG = 035
(572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(572)               Read Const[1] = 0000000000000000
(572)               Write UREG = 0000d435
(572)               Write PageReprio[53] = 0
(574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(574)               Read Const[103] = 0000000000000001
(576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(576)               Read Const[103] = 0000000000000001
(578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(578)               Read Const[26] = 0000000000000400
(578)               Write alu.WR2 = 000000000000d836
(578)               Write cu.Cnt = 3c9
(578)               Write PHYSPG = 036
(580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(580)               Read Const[1] = 0000000000000000
(580)               Write UREG = 0000d836
(580)               Write PageReprio[54] = 0
(582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(582)               Read Const[103] = 0000000000000001
(584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(584)               Read Const[103] = 0000000000000001
(586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(586)               Read Const[26] = 0000000000000400
(586)               Write alu.WR2 = 000000000000dc37
(586)               Write cu.Cnt = 3c8
(586)               Write PHYSPG = 037
(588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(588)               Read Const[1] = 0000000000000000
(588)               Write UREG = 0000dc37
(588)               Write PageReprio[55] = 0
(590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(590)               Read Const[103] = 0000000000000001
(592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(592)               Read Const[103] = 0000000000000001
(594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(594)               Read Const[26] = 0000000000000400
(594)               Write alu.WR2 = 000000000000e038
(594)               Write cu.Cnt = 3c7
(594)               Write PHYSPG = 038
(596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(596)               Read Const[1] = 0000000000000000
(596)               Write UREG = 0000e038
(596)               Write PageReprio[56] = 0
(598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(598)               Read Const[103] = 0000000000000001
(600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(600)               Read Const[103] = 0000000000000001
(602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(602)               Read Const[26] = 0000000000000400
(602)               Write alu.WR2 = 000000000000e439
(602)               Write cu.Cnt = 3c6
(602)               Write PHYSPG = 039
(604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(604)               Read Const[1] = 0000000000000000
(604)               Write UREG = 0000e439
(604)               Write PageReprio[57] = 0
(606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(606)               Read Const[103] = 0000000000000001
(608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(608)               Read Const[103] = 0000000000000001
(610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(610)               Read Const[26] = 0000000000000400
(610)               Write alu.WR2 = 000000000000e83a
(610)               Write cu.Cnt = 3c5
(610)               Write PHYSPG = 03a
(612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(612)               Read Const[1] = 0000000000000000
(612)               Write UREG = 0000e83a
(612)               Write PageReprio[58] = 0
(614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(614)               Read Const[103] = 0000000000000001
(616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(616)               Read Const[103] = 0000000000000001
(618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(618)               Read Const[26] = 0000000000000400
(618)               Write alu.WR2 = 000000000000ec3b
(618)               Write cu.Cnt = 3c4
(618)               Write PHYSPG = 03b
(620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(620)               Read Const[1] = 0000000000000000
(620)               Write UREG = 0000ec3b
(620)               Write PageReprio[59] = 0
(622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(622)               Read Const[103] = 0000000000000001
(624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(624)               Read Const[103] = 0000000000000001
(626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(626)               Read Const[26] = 0000000000000400
(626)               Write alu.WR2 = 000000000000f03c
(626)               Write cu.Cnt = 3c3
(626)               Write PHYSPG = 03c
(628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(628)               Read Const[1] = 0000000000000000
(628)               Write UREG = 0000f03c
(628)               Write PageReprio[60] = 0
(630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(630)               Read Const[103] = 0000000000000001
(632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(632)               Read Const[103] = 0000000000000001
(634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(634)               Read Const[26] = 0000000000000400
(634)               Write alu.WR2 = 000000000000f43d
(634)               Write cu.Cnt = 3c2
(634)               Write PHYSPG = 03d
(636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(636)               Read Const[1] = 0000000000000000
(636)               Write UREG = 0000f43d
(636)               Write PageReprio[61] = 0
(638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(638)               Read Const[103] = 0000000000000001
(640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(640)               Read Const[103] = 0000000000000001
(642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(642)               Read Const[26] = 0000000000000400
(642)               Write alu.WR2 = 000000000000f83e
(642)               Write cu.Cnt = 3c1
(642)               Write PHYSPG = 03e
(644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(644)               Read Const[1] = 0000000000000000
(644)               Write UREG = 0000f83e
(644)               Write PageReprio[62] = 0
(646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(646)               Read Const[103] = 0000000000000001
(648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(648)               Read Const[103] = 0000000000000001
(650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(650)               Read Const[26] = 0000000000000400
(650)               Write alu.WR2 = 000000000000fc3f
(650)               Write cu.Cnt = 3c0
(650)               Write PHYSPG = 03f
(652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(652)               Read Const[1] = 0000000000000000
(652)               Write UREG = 0000fc3f
(652)               Write PageReprio[63] = 0
(654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(654)               Read Const[103] = 0000000000000001
(656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(656)               Read Const[103] = 0000000000000001
(658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(658)               Read Const[26] = 0000000000000400
(658)               Write alu.WR2 = 0000000000010040
(658)               Write cu.Cnt = 3bf
(658)               Write PHYSPG = 040
(660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(660)               Read Const[1] = 0000000000000000
(660)               Write UREG = 00010040
(660)               Write PageReprio[64] = 0
(662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(662)               Read Const[103] = 0000000000000001
(664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(664)               Read Const[103] = 0000000000000001
(666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(666)               Read Const[26] = 0000000000000400
(666)               Write alu.WR2 = 0000000000010441
(666)               Write cu.Cnt = 3be
(666)               Write PHYSPG = 041
(668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(668)               Read Const[1] = 0000000000000000
(668)               Write UREG = 00010441
(668)               Write PageReprio[65] = 0
(670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(670)               Read Const[103] = 0000000000000001
(672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(672)               Read Const[103] = 0000000000000001
(674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(674)               Read Const[26] = 0000000000000400
(674)               Write alu.WR2 = 0000000000010842
(674)               Write cu.Cnt = 3bd
(674)               Write PHYSPG = 042
(676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(676)               Read Const[1] = 0000000000000000
(676)               Write UREG = 00010842
(676)               Write PageReprio[66] = 0
(678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(678)               Read Const[103] = 0000000000000001
(680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(680)               Read Const[103] = 0000000000000001
(682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(682)               Read Const[26] = 0000000000000400
(682)               Write alu.WR2 = 0000000000010c43
(682)               Write cu.Cnt = 3bc
(682)               Write PHYSPG = 043
(684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(684)               Read Const[1] = 0000000000000000
(684)               Write UREG = 00010c43
(684)               Write PageReprio[67] = 0
(686) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(686)               Read Const[103] = 0000000000000001
(688) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(688)               Read Const[103] = 0000000000000001
(690) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(690)               Read Const[26] = 0000000000000400
(690)               Write alu.WR2 = 0000000000011044
(690)               Write cu.Cnt = 3bb
(690)               Write PHYSPG = 044
(692) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(692)               Read Const[1] = 0000000000000000
(692)               Write UREG = 00011044
(692)               Write PageReprio[68] = 0
(694) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(694)               Read Const[103] = 0000000000000001
(696) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(696)               Read Const[103] = 0000000000000001
(698) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(698)               Read Const[26] = 0000000000000400
(698)               Write alu.WR2 = 0000000000011445
(698)               Write cu.Cnt = 3ba
(698)               Write PHYSPG = 045
(700) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(700)               Read Const[1] = 0000000000000000
(700)               Write UREG = 00011445
(700)               Write PageReprio[69] = 0
(702) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(702)               Read Const[103] = 0000000000000001
(704) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(704)               Read Const[103] = 0000000000000001
(706) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(706)               Read Const[26] = 0000000000000400
(706)               Write alu.WR2 = 0000000000011846
(706)               Write cu.Cnt = 3b9
(706)               Write PHYSPG = 046
(708) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(708)               Read Const[1] = 0000000000000000
(708)               Write UREG = 00011846
(708)               Write PageReprio[70] = 0
(710) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(710)               Read Const[103] = 0000000000000001
(712) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(712)               Read Const[103] = 0000000000000001
(714) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(714)               Read Const[26] = 0000000000000400
(714)               Write alu.WR2 = 0000000000011c47
(714)               Write cu.Cnt = 3b8
(714)               Write PHYSPG = 047
(716) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(716)               Read Const[1] = 0000000000000000
(716)               Write UREG = 00011c47
(716)               Write PageReprio[71] = 0
(718) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(718)               Read Const[103] = 0000000000000001
(720) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(720)               Read Const[103] = 0000000000000001
(722) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(722)               Read Const[26] = 0000000000000400
(722)               Write alu.WR2 = 0000000000012048
(722)               Write cu.Cnt = 3b7
(722)               Write PHYSPG = 048
(724) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(724)               Read Const[1] = 0000000000000000
(724)               Write UREG = 00012048
(724)               Write PageReprio[72] = 0
(726) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(726)               Read Const[103] = 0000000000000001
(728) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(728)               Read Const[103] = 0000000000000001
(730) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(730)               Read Const[26] = 0000000000000400
(730)               Write alu.WR2 = 0000000000012449
(730)               Write cu.Cnt = 3b6
(730)               Write PHYSPG = 049
(732) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(732)               Read Const[1] = 0000000000000000
(732)               Write UREG = 00012449
(732)               Write PageReprio[73] = 0
(734) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(734)               Read Const[103] = 0000000000000001
(736) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(736)               Read Const[103] = 0000000000000001
(738) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(738)               Read Const[26] = 0000000000000400
(738)               Write alu.WR2 = 000000000001284a
(738)               Write cu.Cnt = 3b5
(738)               Write PHYSPG = 04a
(740) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(740)               Read Const[1] = 0000000000000000
(740)               Write UREG = 0001284a
(740)               Write PageReprio[74] = 0
(742) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(742)               Read Const[103] = 0000000000000001
(744) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(744)               Read Const[103] = 0000000000000001
(746) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(746)               Read Const[26] = 0000000000000400
(746)               Write alu.WR2 = 0000000000012c4b
(746)               Write cu.Cnt = 3b4
(746)               Write PHYSPG = 04b
(748) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(748)               Read Const[1] = 0000000000000000
(748)               Write UREG = 00012c4b
(748)               Write PageReprio[75] = 0
(750) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(750)               Read Const[103] = 0000000000000001
(752) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(752)               Read Const[103] = 0000000000000001
(754) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(754)               Read Const[26] = 0000000000000400
(754)               Write alu.WR2 = 000000000001304c
(754)               Write cu.Cnt = 3b3
(754)               Write PHYSPG = 04c
(756) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(756)               Read Const[1] = 0000000000000000
(756)               Write UREG = 0001304c
(756)               Write PageReprio[76] = 0
(758) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(758)               Read Const[103] = 0000000000000001
(760) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(760)               Read Const[103] = 0000000000000001
(762) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(762)               Read Const[26] = 0000000000000400
(762)               Write alu.WR2 = 000000000001344d
(762)               Write cu.Cnt = 3b2
(762)               Write PHYSPG = 04d
(764) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(764)               Read Const[1] = 0000000000000000
(764)               Write UREG = 0001344d
(764)               Write PageReprio[77] = 0
(766) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(766)               Read Const[103] = 0000000000000001
(768) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(768)               Read Const[103] = 0000000000000001
(770) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(770)               Read Const[26] = 0000000000000400
(770)               Write alu.WR2 = 000000000001384e
(770)               Write cu.Cnt = 3b1
(770)               Write PHYSPG = 04e
(772) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(772)               Read Const[1] = 0000000000000000
(772)               Write UREG = 0001384e
(772)               Write PageReprio[78] = 0
(774) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(774)               Read Const[103] = 0000000000000001
(776) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(776)               Read Const[103] = 0000000000000001
(778) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(778)               Read Const[26] = 0000000000000400
(778)               Write alu.WR2 = 0000000000013c4f
(778)               Write cu.Cnt = 3b0
(778)               Write PHYSPG = 04f
(780) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(780)               Read Const[1] = 0000000000000000
(780)               Write UREG = 00013c4f
(780)               Write PageReprio[79] = 0
(782) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(782)               Read Const[103] = 0000000000000001
(784) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(784)               Read Const[103] = 0000000000000001
(786) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(786)               Read Const[26] = 0000000000000400
(786)               Write alu.WR2 = 0000000000014050
(786)               Write cu.Cnt = 3af
(786)               Write PHYSPG = 050
(788) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(788)               Read Const[1] = 0000000000000000
(788)               Write UREG = 00014050
(788)               Write PageReprio[80] = 0
(790) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(790)               Read Const[103] = 0000000000000001
(792) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(792)               Read Const[103] = 0000000000000001
(794) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(794)               Read Const[26] = 0000000000000400
(794)               Write alu.WR2 = 0000000000014451
(794)               Write cu.Cnt = 3ae
(794)               Write PHYSPG = 051
(796) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(796)               Read Const[1] = 0000000000000000
(796)               Write UREG = 00014451
(796)               Write PageReprio[81] = 0
(798) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(798)               Read Const[103] = 0000000000000001
(800) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(800)               Read Const[103] = 0000000000000001
(802) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(802)               Read Const[26] = 0000000000000400
(802)               Write alu.WR2 = 0000000000014852
(802)               Write cu.Cnt = 3ad
(802)               Write PHYSPG = 052
(804) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(804)               Read Const[1] = 0000000000000000
(804)               Write UREG = 00014852
(804)               Write PageReprio[82] = 0
(806) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(806)               Read Const[103] = 0000000000000001
(808) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(808)               Read Const[103] = 0000000000000001
(810) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(810)               Read Const[26] = 0000000000000400
(810)               Write alu.WR2 = 0000000000014c53
(810)               Write cu.Cnt = 3ac
(810)               Write PHYSPG = 053
(812) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(812)               Read Const[1] = 0000000000000000
(812)               Write UREG = 00014c53
(812)               Write PageReprio[83] = 0
(814) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(814)               Read Const[103] = 0000000000000001
(816) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(816)               Read Const[103] = 0000000000000001
(818) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(818)               Read Const[26] = 0000000000000400
(818)               Write alu.WR2 = 0000000000015054
(818)               Write cu.Cnt = 3ab
(818)               Write PHYSPG = 054
(820) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(820)               Read Const[1] = 0000000000000000
(820)               Write UREG = 00015054
(820)               Write PageReprio[84] = 0
(822) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(822)               Read Const[103] = 0000000000000001
(824) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(824)               Read Const[103] = 0000000000000001
(826) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(826)               Read Const[26] = 0000000000000400
(826)               Write alu.WR2 = 0000000000015455
(826)               Write cu.Cnt = 3aa
(826)               Write PHYSPG = 055
(828) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(828)               Read Const[1] = 0000000000000000
(828)               Write UREG = 00015455
(828)               Write PageReprio[85] = 0
(830) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(830)               Read Const[103] = 0000000000000001
(832) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(832)               Read Const[103] = 0000000000000001
(834) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(834)               Read Const[26] = 0000000000000400
(834)               Write alu.WR2 = 0000000000015856
(834)               Write cu.Cnt = 3a9
(834)               Write PHYSPG = 056
(836) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(836)               Read Const[1] = 0000000000000000
(836)               Write UREG = 00015856
(836)               Write PageReprio[86] = 0
(838) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(838)               Read Const[103] = 0000000000000001
(840) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(840)               Read Const[103] = 0000000000000001
(842) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(842)               Read Const[26] = 0000000000000400
(842)               Write alu.WR2 = 0000000000015c57
(842)               Write cu.Cnt = 3a8
(842)               Write PHYSPG = 057
(844) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(844)               Read Const[1] = 0000000000000000
(844)               Write UREG = 00015c57
(844)               Write PageReprio[87] = 0
(846) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(846)               Read Const[103] = 0000000000000001
(848) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(848)               Read Const[103] = 0000000000000001
(850) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(850)               Read Const[26] = 0000000000000400
(850)               Write alu.WR2 = 0000000000016058
(850)               Write cu.Cnt = 3a7
(850)               Write PHYSPG = 058
(852) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(852)               Read Const[1] = 0000000000000000
(852)               Write UREG = 00016058
(852)               Write PageReprio[88] = 0
(854) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(854)               Read Const[103] = 0000000000000001
(856) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(856)               Read Const[103] = 0000000000000001
(858) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(858)               Read Const[26] = 0000000000000400
(858)               Write alu.WR2 = 0000000000016459
(858)               Write cu.Cnt = 3a6
(858)               Write PHYSPG = 059
(860) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(860)               Read Const[1] = 0000000000000000
(860)               Write UREG = 00016459
(860)               Write PageReprio[89] = 0
(862) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(862)               Read Const[103] = 0000000000000001
(864) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(864)               Read Const[103] = 0000000000000001
(866) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(866)               Read Const[26] = 0000000000000400
(866)               Write alu.WR2 = 000000000001685a
(866)               Write cu.Cnt = 3a5
(866)               Write PHYSPG = 05a
(868) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(868)               Read Const[1] = 0000000000000000
(868)               Write UREG = 0001685a
(868)               Write PageReprio[90] = 0
(870) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(870)               Read Const[103] = 0000000000000001
(872) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(872)               Read Const[103] = 0000000000000001
(874) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(874)               Read Const[26] = 0000000000000400
(874)               Write alu.WR2 = 0000000000016c5b
(874)               Write cu.Cnt = 3a4
(874)               Write PHYSPG = 05b
(876) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(876)               Read Const[1] = 0000000000000000
(876)               Write UREG = 00016c5b
(876)               Write PageReprio[91] = 0
(878) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(878)               Read Const[103] = 0000000000000001
(880) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(880)               Read Const[103] = 0000000000000001
(882) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(882)               Read Const[26] = 0000000000000400
(882)               Write alu.WR2 = 000000000001705c
(882)               Write cu.Cnt = 3a3
(882)               Write PHYSPG = 05c
(884) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(884)               Read Const[1] = 0000000000000000
(884)               Write UREG = 0001705c
(884)               Write PageReprio[92] = 0
(886) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(886)               Read Const[103] = 0000000000000001
(888) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(888)               Read Const[103] = 0000000000000001
(890) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(890)               Read Const[26] = 0000000000000400
(890)               Write alu.WR2 = 000000000001745d
(890)               Write cu.Cnt = 3a2
(890)               Write PHYSPG = 05d
(892) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(892)               Read Const[1] = 0000000000000000
(892)               Write UREG = 0001745d
(892)               Write PageReprio[93] = 0
(894) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(894)               Read Const[103] = 0000000000000001
(896) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(896)               Read Const[103] = 0000000000000001
(898) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(898)               Read Const[26] = 0000000000000400
(898)               Write alu.WR2 = 000000000001785e
(898)               Write cu.Cnt = 3a1
(898)               Write PHYSPG = 05e
(900) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(900)               Read Const[1] = 0000000000000000
(900)               Write UREG = 0001785e
(900)               Write PageReprio[94] = 0
(902) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(902)               Read Const[103] = 0000000000000001
(904) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(904)               Read Const[103] = 0000000000000001
(906) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(906)               Read Const[26] = 0000000000000400
(906)               Write alu.WR2 = 0000000000017c5f
(906)               Write cu.Cnt = 3a0
(906)               Write PHYSPG = 05f
(908) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(908)               Read Const[1] = 0000000000000000
(908)               Write UREG = 00017c5f
(908)               Write PageReprio[95] = 0
(910) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(910)               Read Const[103] = 0000000000000001
(912) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(912)               Read Const[103] = 0000000000000001
(914) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(914)               Read Const[26] = 0000000000000400
(914)               Write alu.WR2 = 0000000000018060
(914)               Write cu.Cnt = 39f
(914)               Write PHYSPG = 060
(916) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(916)               Read Const[1] = 0000000000000000
(916)               Write UREG = 00018060
(916)               Write PageReprio[96] = 0
(918) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(918)               Read Const[103] = 0000000000000001
(920) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(920)               Read Const[103] = 0000000000000001
(922) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(922)               Read Const[26] = 0000000000000400
(922)               Write alu.WR2 = 0000000000018461
(922)               Write cu.Cnt = 39e
(922)               Write PHYSPG = 061
(924) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(924)               Read Const[1] = 0000000000000000
(924)               Write UREG = 00018461
(924)               Write PageReprio[97] = 0
(926) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(926)               Read Const[103] = 0000000000000001
(928) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(928)               Read Const[103] = 0000000000000001
(930) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(930)               Read Const[26] = 0000000000000400
(930)               Write alu.WR2 = 0000000000018862
(930)               Write cu.Cnt = 39d
(930)               Write PHYSPG = 062
(932) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(932)               Read Const[1] = 0000000000000000
(932)               Write UREG = 00018862
(932)               Write PageReprio[98] = 0
(934) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(934)               Read Const[103] = 0000000000000001
(936) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(936)               Read Const[103] = 0000000000000001
(938) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(938)               Read Const[26] = 0000000000000400
(938)               Write alu.WR2 = 0000000000018c63
(938)               Write cu.Cnt = 39c
(938)               Write PHYSPG = 063
(940) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(940)               Read Const[1] = 0000000000000000
(940)               Write UREG = 00018c63
(940)               Write PageReprio[99] = 0
(942) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(942)               Read Const[103] = 0000000000000001
(944) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(944)               Read Const[103] = 0000000000000001
(946) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(946)               Read Const[26] = 0000000000000400
(946)               Write alu.WR2 = 0000000000019064
(946)               Write cu.Cnt = 39b
(946)               Write PHYSPG = 064
(948) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(948)               Read Const[1] = 0000000000000000
(948)               Write UREG = 00019064
(948)               Write PageReprio[100] = 0
(950) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(950)               Read Const[103] = 0000000000000001
(952) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(952)               Read Const[103] = 0000000000000001
(954) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(954)               Read Const[26] = 0000000000000400
(954)               Write alu.WR2 = 0000000000019465
(954)               Write cu.Cnt = 39a
(954)               Write PHYSPG = 065
(956) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(956)               Read Const[1] = 0000000000000000
(956)               Write UREG = 00019465
(956)               Write PageReprio[101] = 0
(958) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(958)               Read Const[103] = 0000000000000001
(960) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(960)               Read Const[103] = 0000000000000001
(962) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(962)               Read Const[26] = 0000000000000400
(962)               Write alu.WR2 = 0000000000019866
(962)               Write cu.Cnt = 399
(962)               Write PHYSPG = 066
(964) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(964)               Read Const[1] = 0000000000000000
(964)               Write UREG = 00019866
(964)               Write PageReprio[102] = 0
(966) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(966)               Read Const[103] = 0000000000000001
(968) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(968)               Read Const[103] = 0000000000000001
(970) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(970)               Read Const[26] = 0000000000000400
(970)               Write alu.WR2 = 0000000000019c67
(970)               Write cu.Cnt = 398
(970)               Write PHYSPG = 067
(972) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(972)               Read Const[1] = 0000000000000000
(972)               Write UREG = 00019c67
(972)               Write PageReprio[103] = 0
(974) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(974)               Read Const[103] = 0000000000000001
(976) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(976)               Read Const[103] = 0000000000000001
(978) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(978)               Read Const[26] = 0000000000000400
(978)               Write alu.WR2 = 000000000001a068
(978)               Write cu.Cnt = 397
(978)               Write PHYSPG = 068
(980) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(980)               Read Const[1] = 0000000000000000
(980)               Write UREG = 0001a068
(980)               Write PageReprio[104] = 0
(982) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(982)               Read Const[103] = 0000000000000001
(984) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(984)               Read Const[103] = 0000000000000001
(986) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(986)               Read Const[26] = 0000000000000400
(986)               Write alu.WR2 = 000000000001a469
(986)               Write cu.Cnt = 396
(986)               Write PHYSPG = 069
(988) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(988)               Read Const[1] = 0000000000000000
(988)               Write UREG = 0001a469
(988)               Write PageReprio[105] = 0
(990) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(990)               Read Const[103] = 0000000000000001
(992) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(992)               Read Const[103] = 0000000000000001
(994) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(994)               Read Const[26] = 0000000000000400
(994)               Write alu.WR2 = 000000000001a86a
(994)               Write cu.Cnt = 395
(994)               Write PHYSPG = 06a
(996) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(996)               Read Const[1] = 0000000000000000
(996)               Write UREG = 0001a86a
(996)               Write PageReprio[106] = 0
(998) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(998)               Read Const[103] = 0000000000000001
(1000) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1000)               Read Const[103] = 0000000000000001
```

Пропускаем...

```
(32000) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32000)               Read Const[103] = 0000000000000001
(32002) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32002)               Read Const[103] = 0000000000000001
(32004) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32004)               Read Const[26] = 0000000000000400
(32004)               Write alu.WR2 = 00000000000e338c
(32004)               Write cu.Cnt = 073
(32004)               Write PHYSPG = 38c
(32006) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32006)               Read Const[1] = 0000000000000000
(32006)               Write UREG = 000e338c
(32008) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32008)               Read Const[103] = 0000000000000001
(32010) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32010)               Read Const[103] = 0000000000000001
(32012) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32012)               Read Const[26] = 0000000000000400
(32012)               Write alu.WR2 = 00000000000e378d
(32012)               Write cu.Cnt = 072
(32012)               Write PHYSPG = 38d
(32014) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32014)               Read Const[1] = 0000000000000000
(32014)               Write UREG = 000e378d
(32016) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32016)               Read Const[103] = 0000000000000001
(32018) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32018)               Read Const[103] = 0000000000000001
(32020) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32020)               Read Const[26] = 0000000000000400
(32020)               Write alu.WR2 = 00000000000e3b8e
(32020)               Write cu.Cnt = 071
(32020)               Write PHYSPG = 38e
(32022) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32022)               Read Const[1] = 0000000000000000
(32022)               Write UREG = 000e3b8e
(32024) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32024)               Read Const[103] = 0000000000000001
(32026) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32026)               Read Const[103] = 0000000000000001
(32028) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32028)               Read Const[26] = 0000000000000400
(32028)               Write alu.WR2 = 00000000000e3f8f
(32028)               Write cu.Cnt = 070
(32028)               Write PHYSPG = 38f
(32030) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32030)               Read Const[1] = 0000000000000000
(32030)               Write UREG = 000e3f8f
(32032) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32032)               Read Const[103] = 0000000000000001
(32034) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32034)               Read Const[103] = 0000000000000001
(32036) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32036)               Read Const[26] = 0000000000000400
(32036)               Write alu.WR2 = 00000000000e4390
(32036)               Write cu.Cnt = 06f
(32036)               Write PHYSPG = 390
(32038) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32038)               Read Const[1] = 0000000000000000
(32038)               Write UREG = 000e4390
(32040) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32040)               Read Const[103] = 0000000000000001
(32042) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32042)               Read Const[103] = 0000000000000001
(32044) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32044)               Read Const[26] = 0000000000000400
(32044)               Write alu.WR2 = 00000000000e4791
(32044)               Write cu.Cnt = 06e
(32044)               Write PHYSPG = 391
(32046) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32046)               Read Const[1] = 0000000000000000
(32046)               Write UREG = 000e4791
(32048) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32048)               Read Const[103] = 0000000000000001
(32050) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32050)               Read Const[103] = 0000000000000001
(32052) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32052)               Read Const[26] = 0000000000000400
(32052)               Write alu.WR2 = 00000000000e4b92
(32052)               Write cu.Cnt = 06d
(32052)               Write PHYSPG = 392
(32054) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32054)               Read Const[1] = 0000000000000000
(32054)               Write UREG = 000e4b92
(32056) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32056)               Read Const[103] = 0000000000000001
(32058) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32058)               Read Const[103] = 0000000000000001
(32060) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32060)               Read Const[26] = 0000000000000400
(32060)               Write alu.WR2 = 00000000000e4f93
(32060)               Write cu.Cnt = 06c
(32060)               Write PHYSPG = 393
(32062) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32062)               Read Const[1] = 0000000000000000
(32062)               Write UREG = 000e4f93
(32064) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32064)               Read Const[103] = 0000000000000001
(32066) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32066)               Read Const[103] = 0000000000000001
(32068) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32068)               Read Const[26] = 0000000000000400
(32068)               Write alu.WR2 = 00000000000e5394
(32068)               Write cu.Cnt = 06b
(32068)               Write PHYSPG = 394
(32070) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32070)               Read Const[1] = 0000000000000000
(32070)               Write UREG = 000e5394
(32072) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32072)               Read Const[103] = 0000000000000001
(32074) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32074)               Read Const[103] = 0000000000000001
(32076) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32076)               Read Const[26] = 0000000000000400
(32076)               Write alu.WR2 = 00000000000e5795
(32076)               Write cu.Cnt = 06a
(32076)               Write PHYSPG = 395
(32078) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32078)               Read Const[1] = 0000000000000000
(32078)               Write UREG = 000e5795
(32080) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32080)               Read Const[103] = 0000000000000001
(32082) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32082)               Read Const[103] = 0000000000000001
(32084) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32084)               Read Const[26] = 0000000000000400
(32084)               Write alu.WR2 = 00000000000e5b96
(32084)               Write cu.Cnt = 069
(32084)               Write PHYSPG = 396
(32086) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32086)               Read Const[1] = 0000000000000000
(32086)               Write UREG = 000e5b96
(32088) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32088)               Read Const[103] = 0000000000000001
(32090) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32090)               Read Const[103] = 0000000000000001
(32092) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32092)               Read Const[26] = 0000000000000400
(32092)               Write alu.WR2 = 00000000000e5f97
(32092)               Write cu.Cnt = 068
(32092)               Write PHYSPG = 397
(32094) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32094)               Read Const[1] = 0000000000000000
(32094)               Write UREG = 000e5f97
(32096) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32096)               Read Const[103] = 0000000000000001
(32098) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32098)               Read Const[103] = 0000000000000001
(32100) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32100)               Read Const[26] = 0000000000000400
(32100)               Write alu.WR2 = 00000000000e6398
(32100)               Write cu.Cnt = 067
(32100)               Write PHYSPG = 398
(32102) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32102)               Read Const[1] = 0000000000000000
(32102)               Write UREG = 000e6398
(32104) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32104)               Read Const[103] = 0000000000000001
(32106) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32106)               Read Const[103] = 0000000000000001
(32108) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32108)               Read Const[26] = 0000000000000400
(32108)               Write alu.WR2 = 00000000000e6799
(32108)               Write cu.Cnt = 066
(32108)               Write PHYSPG = 399
(32110) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32110)               Read Const[1] = 0000000000000000
(32110)               Write UREG = 000e6799
(32112) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32112)               Read Const[103] = 0000000000000001
(32114) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32114)               Read Const[103] = 0000000000000001
(32116) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32116)               Read Const[26] = 0000000000000400
(32116)               Write alu.WR2 = 00000000000e6b9a
(32116)               Write cu.Cnt = 065
(32116)               Write PHYSPG = 39a
(32118) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32118)               Read Const[1] = 0000000000000000
(32118)               Write UREG = 000e6b9a
(32120) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32120)               Read Const[103] = 0000000000000001
(32122) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32122)               Read Const[103] = 0000000000000001
(32124) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32124)               Read Const[26] = 0000000000000400
(32124)               Write alu.WR2 = 00000000000e6f9b
(32124)               Write cu.Cnt = 064
(32124)               Write PHYSPG = 39b
(32126) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32126)               Read Const[1] = 0000000000000000
(32126)               Write UREG = 000e6f9b
(32128) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32128)               Read Const[103] = 0000000000000001
(32130) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32130)               Read Const[103] = 0000000000000001
(32132) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32132)               Read Const[26] = 0000000000000400
(32132)               Write alu.WR2 = 00000000000e739c
(32132)               Write cu.Cnt = 063
(32132)               Write PHYSPG = 39c
(32134) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32134)               Read Const[1] = 0000000000000000
(32134)               Write UREG = 000e739c
(32136) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32136)               Read Const[103] = 0000000000000001
(32138) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32138)               Read Const[103] = 0000000000000001
(32140) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32140)               Read Const[26] = 0000000000000400
(32140)               Write alu.WR2 = 00000000000e779d
(32140)               Write cu.Cnt = 062
(32140)               Write PHYSPG = 39d
(32142) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32142)               Read Const[1] = 0000000000000000
(32142)               Write UREG = 000e779d
(32144) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32144)               Read Const[103] = 0000000000000001
(32146) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32146)               Read Const[103] = 0000000000000001
(32148) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32148)               Read Const[26] = 0000000000000400
(32148)               Write alu.WR2 = 00000000000e7b9e
(32148)               Write cu.Cnt = 061
(32148)               Write PHYSPG = 39e
(32150) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32150)               Read Const[1] = 0000000000000000
(32150)               Write UREG = 000e7b9e
(32152) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32152)               Read Const[103] = 0000000000000001
(32154) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32154)               Read Const[103] = 0000000000000001
(32156) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32156)               Read Const[26] = 0000000000000400
(32156)               Write alu.WR2 = 00000000000e7f9f
(32156)               Write cu.Cnt = 060
(32156)               Write PHYSPG = 39f
(32158) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32158)               Read Const[1] = 0000000000000000
(32158)               Write UREG = 000e7f9f
(32160) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32160)               Read Const[103] = 0000000000000001
(32162) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32162)               Read Const[103] = 0000000000000001
(32164) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32164)               Read Const[26] = 0000000000000400
(32164)               Write alu.WR2 = 00000000000e83a0
(32164)               Write cu.Cnt = 05f
(32164)               Write PHYSPG = 3a0
(32166) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32166)               Read Const[1] = 0000000000000000
(32166)               Write UREG = 000e83a0
(32168) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32168)               Read Const[103] = 0000000000000001
(32170) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32170)               Read Const[103] = 0000000000000001
(32172) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32172)               Read Const[26] = 0000000000000400
(32172)               Write alu.WR2 = 00000000000e87a1
(32172)               Write cu.Cnt = 05e
(32172)               Write PHYSPG = 3a1
(32174) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32174)               Read Const[1] = 0000000000000000
(32174)               Write UREG = 000e87a1
(32176) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32176)               Read Const[103] = 0000000000000001
(32178) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32178)               Read Const[103] = 0000000000000001
(32180) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32180)               Read Const[26] = 0000000000000400
(32180)               Write alu.WR2 = 00000000000e8ba2
(32180)               Write cu.Cnt = 05d
(32180)               Write PHYSPG = 3a2
(32182) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32182)               Read Const[1] = 0000000000000000
(32182)               Write UREG = 000e8ba2
(32184) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32184)               Read Const[103] = 0000000000000001
(32186) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32186)               Read Const[103] = 0000000000000001
(32188) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32188)               Read Const[26] = 0000000000000400
(32188)               Write alu.WR2 = 00000000000e8fa3
(32188)               Write cu.Cnt = 05c
(32188)               Write PHYSPG = 3a3
(32190) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32190)               Read Const[1] = 0000000000000000
(32190)               Write UREG = 000e8fa3
(32192) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32192)               Read Const[103] = 0000000000000001
(32194) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32194)               Read Const[103] = 0000000000000001
(32196) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32196)               Read Const[26] = 0000000000000400
(32196)               Write alu.WR2 = 00000000000e93a4
(32196)               Write cu.Cnt = 05b
(32196)               Write PHYSPG = 3a4
(32198) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32198)               Read Const[1] = 0000000000000000
(32198)               Write UREG = 000e93a4
(32200) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32200)               Read Const[103] = 0000000000000001
(32202) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32202)               Read Const[103] = 0000000000000001
(32204) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32204)               Read Const[26] = 0000000000000400
(32204)               Write alu.WR2 = 00000000000e97a5
(32204)               Write cu.Cnt = 05a
(32204)               Write PHYSPG = 3a5
(32206) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32206)               Read Const[1] = 0000000000000000
(32206)               Write UREG = 000e97a5
(32208) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32208)               Read Const[103] = 0000000000000001
(32210) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32210)               Read Const[103] = 0000000000000001
(32212) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32212)               Read Const[26] = 0000000000000400
(32212)               Write alu.WR2 = 00000000000e9ba6
(32212)               Write cu.Cnt = 059
(32212)               Write PHYSPG = 3a6
(32214) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32214)               Read Const[1] = 0000000000000000
(32214)               Write UREG = 000e9ba6
(32216) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32216)               Read Const[103] = 0000000000000001
(32218) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32218)               Read Const[103] = 0000000000000001
(32220) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32220)               Read Const[26] = 0000000000000400
(32220)               Write alu.WR2 = 00000000000e9fa7
(32220)               Write cu.Cnt = 058
(32220)               Write PHYSPG = 3a7
(32222) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32222)               Read Const[1] = 0000000000000000
(32222)               Write UREG = 000e9fa7
(32224) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32224)               Read Const[103] = 0000000000000001
(32226) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32226)               Read Const[103] = 0000000000000001
(32228) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32228)               Read Const[26] = 0000000000000400
(32228)               Write alu.WR2 = 00000000000ea3a8
(32228)               Write cu.Cnt = 057
(32228)               Write PHYSPG = 3a8
(32230) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32230)               Read Const[1] = 0000000000000000
(32230)               Write UREG = 000ea3a8
(32232) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32232)               Read Const[103] = 0000000000000001
(32234) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32234)               Read Const[103] = 0000000000000001
(32236) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32236)               Read Const[26] = 0000000000000400
(32236)               Write alu.WR2 = 00000000000ea7a9
(32236)               Write cu.Cnt = 056
(32236)               Write PHYSPG = 3a9
(32238) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32238)               Read Const[1] = 0000000000000000
(32238)               Write UREG = 000ea7a9
(32240) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32240)               Read Const[103] = 0000000000000001
(32242) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32242)               Read Const[103] = 0000000000000001
(32244) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32244)               Read Const[26] = 0000000000000400
(32244)               Write alu.WR2 = 00000000000eabaa
(32244)               Write cu.Cnt = 055
(32244)               Write PHYSPG = 3aa
(32246) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32246)               Read Const[1] = 0000000000000000
(32246)               Write UREG = 000eabaa
(32248) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32248)               Read Const[103] = 0000000000000001
(32250) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32250)               Read Const[103] = 0000000000000001
(32252) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32252)               Read Const[26] = 0000000000000400
(32252)               Write alu.WR2 = 00000000000eafab
(32252)               Write cu.Cnt = 054
(32252)               Write PHYSPG = 3ab
(32254) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32254)               Read Const[1] = 0000000000000000
(32254)               Write UREG = 000eafab
(32256) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32256)               Read Const[103] = 0000000000000001
(32258) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32258)               Read Const[103] = 0000000000000001
(32260) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32260)               Read Const[26] = 0000000000000400
(32260)               Write alu.WR2 = 00000000000eb3ac
(32260)               Write cu.Cnt = 053
(32260)               Write PHYSPG = 3ac
(32262) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32262)               Read Const[1] = 0000000000000000
(32262)               Write UREG = 000eb3ac
(32264) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32264)               Read Const[103] = 0000000000000001
(32266) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32266)               Read Const[103] = 0000000000000001
(32268) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32268)               Read Const[26] = 0000000000000400
(32268)               Write alu.WR2 = 00000000000eb7ad
(32268)               Write cu.Cnt = 052
(32268)               Write PHYSPG = 3ad
(32270) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32270)               Read Const[1] = 0000000000000000
(32270)               Write UREG = 000eb7ad
(32272) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32272)               Read Const[103] = 0000000000000001
(32274) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32274)               Read Const[103] = 0000000000000001
(32276) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32276)               Read Const[26] = 0000000000000400
(32276)               Write alu.WR2 = 00000000000ebbae
(32276)               Write cu.Cnt = 051
(32276)               Write PHYSPG = 3ae
(32278) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32278)               Read Const[1] = 0000000000000000
(32278)               Write UREG = 000ebbae
(32280) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32280)               Read Const[103] = 0000000000000001
(32282) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32282)               Read Const[103] = 0000000000000001
(32284) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32284)               Read Const[26] = 0000000000000400
(32284)               Write alu.WR2 = 00000000000ebfaf
(32284)               Write cu.Cnt = 050
(32284)               Write PHYSPG = 3af
(32286) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32286)               Read Const[1] = 0000000000000000
(32286)               Write UREG = 000ebfaf
(32288) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32288)               Read Const[103] = 0000000000000001
(32290) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32290)               Read Const[103] = 0000000000000001
(32292) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32292)               Read Const[26] = 0000000000000400
(32292)               Write alu.WR2 = 00000000000ec3b0
(32292)               Write cu.Cnt = 04f
(32292)               Write PHYSPG = 3b0
(32294) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32294)               Read Const[1] = 0000000000000000
(32294)               Write UREG = 000ec3b0
(32296) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32296)               Read Const[103] = 0000000000000001
(32298) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32298)               Read Const[103] = 0000000000000001
(32300) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32300)               Read Const[26] = 0000000000000400
(32300)               Write alu.WR2 = 00000000000ec7b1
(32300)               Write cu.Cnt = 04e
(32300)               Write PHYSPG = 3b1
(32302) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32302)               Read Const[1] = 0000000000000000
(32302)               Write UREG = 000ec7b1
(32304) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32304)               Read Const[103] = 0000000000000001
(32306) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32306)               Read Const[103] = 0000000000000001
(32308) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32308)               Read Const[26] = 0000000000000400
(32308)               Write alu.WR2 = 00000000000ecbb2
(32308)               Write cu.Cnt = 04d
(32308)               Write PHYSPG = 3b2
(32310) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32310)               Read Const[1] = 0000000000000000
(32310)               Write UREG = 000ecbb2
(32312) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32312)               Read Const[103] = 0000000000000001
(32314) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32314)               Read Const[103] = 0000000000000001
(32316) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32316)               Read Const[26] = 0000000000000400
(32316)               Write alu.WR2 = 00000000000ecfb3
(32316)               Write cu.Cnt = 04c
(32316)               Write PHYSPG = 3b3
(32318) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32318)               Read Const[1] = 0000000000000000
(32318)               Write UREG = 000ecfb3
(32320) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32320)               Read Const[103] = 0000000000000001
(32322) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32322)               Read Const[103] = 0000000000000001
(32324) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32324)               Read Const[26] = 0000000000000400
(32324)               Write alu.WR2 = 00000000000ed3b4
(32324)               Write cu.Cnt = 04b
(32324)               Write PHYSPG = 3b4
(32326) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32326)               Read Const[1] = 0000000000000000
(32326)               Write UREG = 000ed3b4
(32328) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32328)               Read Const[103] = 0000000000000001
(32330) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32330)               Read Const[103] = 0000000000000001
(32332) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32332)               Read Const[26] = 0000000000000400
(32332)               Write alu.WR2 = 00000000000ed7b5
(32332)               Write cu.Cnt = 04a
(32332)               Write PHYSPG = 3b5
(32334) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32334)               Read Const[1] = 0000000000000000
(32334)               Write UREG = 000ed7b5
(32336) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32336)               Read Const[103] = 0000000000000001
(32338) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32338)               Read Const[103] = 0000000000000001
(32340) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32340)               Read Const[26] = 0000000000000400
(32340)               Write alu.WR2 = 00000000000edbb6
(32340)               Write cu.Cnt = 049
(32340)               Write PHYSPG = 3b6
(32342) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32342)               Read Const[1] = 0000000000000000
(32342)               Write UREG = 000edbb6
(32344) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32344)               Read Const[103] = 0000000000000001
(32346) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32346)               Read Const[103] = 0000000000000001
(32348) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32348)               Read Const[26] = 0000000000000400
(32348)               Write alu.WR2 = 00000000000edfb7
(32348)               Write cu.Cnt = 048
(32348)               Write PHYSPG = 3b7
(32350) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32350)               Read Const[1] = 0000000000000000
(32350)               Write UREG = 000edfb7
(32352) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32352)               Read Const[103] = 0000000000000001
(32354) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32354)               Read Const[103] = 0000000000000001
(32356) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32356)               Read Const[26] = 0000000000000400
(32356)               Write alu.WR2 = 00000000000ee3b8
(32356)               Write cu.Cnt = 047
(32356)               Write PHYSPG = 3b8
(32358) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32358)               Read Const[1] = 0000000000000000
(32358)               Write UREG = 000ee3b8
(32360) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32360)               Read Const[103] = 0000000000000001
(32362) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32362)               Read Const[103] = 0000000000000001
(32364) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32364)               Read Const[26] = 0000000000000400
(32364)               Write alu.WR2 = 00000000000ee7b9
(32364)               Write cu.Cnt = 046
(32364)               Write PHYSPG = 3b9
(32366) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32366)               Read Const[1] = 0000000000000000
(32366)               Write UREG = 000ee7b9
(32368) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32368)               Read Const[103] = 0000000000000001
(32370) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32370)               Read Const[103] = 0000000000000001
(32372) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32372)               Read Const[26] = 0000000000000400
(32372)               Write alu.WR2 = 00000000000eebba
(32372)               Write cu.Cnt = 045
(32372)               Write PHYSPG = 3ba
(32374) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32374)               Read Const[1] = 0000000000000000
(32374)               Write UREG = 000eebba
(32376) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32376)               Read Const[103] = 0000000000000001
(32378) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32378)               Read Const[103] = 0000000000000001
(32380) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32380)               Read Const[26] = 0000000000000400
(32380)               Write alu.WR2 = 00000000000eefbb
(32380)               Write cu.Cnt = 044
(32380)               Write PHYSPG = 3bb
(32382) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32382)               Read Const[1] = 0000000000000000
(32382)               Write UREG = 000eefbb
(32384) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32384)               Read Const[103] = 0000000000000001
(32386) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32386)               Read Const[103] = 0000000000000001
(32388) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32388)               Read Const[26] = 0000000000000400
(32388)               Write alu.WR2 = 00000000000ef3bc
(32388)               Write cu.Cnt = 043
(32388)               Write PHYSPG = 3bc
(32390) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32390)               Read Const[1] = 0000000000000000
(32390)               Write UREG = 000ef3bc
(32392) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32392)               Read Const[103] = 0000000000000001
(32394) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32394)               Read Const[103] = 0000000000000001
(32396) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32396)               Read Const[26] = 0000000000000400
(32396)               Write alu.WR2 = 00000000000ef7bd
(32396)               Write cu.Cnt = 042
(32396)               Write PHYSPG = 3bd
(32398) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32398)               Read Const[1] = 0000000000000000
(32398)               Write UREG = 000ef7bd
(32400) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32400)               Read Const[103] = 0000000000000001
(32402) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32402)               Read Const[103] = 0000000000000001
(32404) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32404)               Read Const[26] = 0000000000000400
(32404)               Write alu.WR2 = 00000000000efbbe
(32404)               Write cu.Cnt = 041
(32404)               Write PHYSPG = 3be
(32406) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32406)               Read Const[1] = 0000000000000000
(32406)               Write UREG = 000efbbe
(32408) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32408)               Read Const[103] = 0000000000000001
(32410) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32410)               Read Const[103] = 0000000000000001
(32412) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32412)               Read Const[26] = 0000000000000400
(32412)               Write alu.WR2 = 00000000000effbf
(32412)               Write cu.Cnt = 040
(32412)               Write PHYSPG = 3bf
(32414) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32414)               Read Const[1] = 0000000000000000
(32414)               Write UREG = 000effbf
(32416) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32416)               Read Const[103] = 0000000000000001
(32418) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32418)               Read Const[103] = 0000000000000001
(32420) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32420)               Read Const[26] = 0000000000000400
(32420)               Write alu.WR2 = 00000000000f03c0
(32420)               Write cu.Cnt = 03f
(32420)               Write PHYSPG = 3c0
(32422) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32422)               Read Const[1] = 0000000000000000
(32422)               Write UREG = 000f03c0
(32424) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32424)               Read Const[103] = 0000000000000001
(32426) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32426)               Read Const[103] = 0000000000000001
(32428) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32428)               Read Const[26] = 0000000000000400
(32428)               Write alu.WR2 = 00000000000f07c1
(32428)               Write cu.Cnt = 03e
(32428)               Write PHYSPG = 3c1
(32430) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32430)               Read Const[1] = 0000000000000000
(32430)               Write UREG = 000f07c1
(32432) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32432)               Read Const[103] = 0000000000000001
(32434) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32434)               Read Const[103] = 0000000000000001
(32436) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32436)               Read Const[26] = 0000000000000400
(32436)               Write alu.WR2 = 00000000000f0bc2
(32436)               Write cu.Cnt = 03d
(32436)               Write PHYSPG = 3c2
(32438) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32438)               Read Const[1] = 0000000000000000
(32438)               Write UREG = 000f0bc2
(32440) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32440)               Read Const[103] = 0000000000000001
(32442) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32442)               Read Const[103] = 0000000000000001
(32444) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32444)               Read Const[26] = 0000000000000400
(32444)               Write alu.WR2 = 00000000000f0fc3
(32444)               Write cu.Cnt = 03c
(32444)               Write PHYSPG = 3c3
(32446) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32446)               Read Const[1] = 0000000000000000
(32446)               Write UREG = 000f0fc3
(32448) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32448)               Read Const[103] = 0000000000000001
(32450) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32450)               Read Const[103] = 0000000000000001
(32452) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32452)               Read Const[26] = 0000000000000400
(32452)               Write alu.WR2 = 00000000000f13c4
(32452)               Write cu.Cnt = 03b
(32452)               Write PHYSPG = 3c4
(32454) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32454)               Read Const[1] = 0000000000000000
(32454)               Write UREG = 000f13c4
(32456) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32456)               Read Const[103] = 0000000000000001
(32458) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32458)               Read Const[103] = 0000000000000001
(32460) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32460)               Read Const[26] = 0000000000000400
(32460)               Write alu.WR2 = 00000000000f17c5
(32460)               Write cu.Cnt = 03a
(32460)               Write PHYSPG = 3c5
(32462) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32462)               Read Const[1] = 0000000000000000
(32462)               Write UREG = 000f17c5
(32464) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32464)               Read Const[103] = 0000000000000001
(32466) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32466)               Read Const[103] = 0000000000000001
(32468) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32468)               Read Const[26] = 0000000000000400
(32468)               Write alu.WR2 = 00000000000f1bc6
(32468)               Write cu.Cnt = 039
(32468)               Write PHYSPG = 3c6
(32470) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32470)               Read Const[1] = 0000000000000000
(32470)               Write UREG = 000f1bc6
(32472) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32472)               Read Const[103] = 0000000000000001
(32474) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32474)               Read Const[103] = 0000000000000001
(32476) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32476)               Read Const[26] = 0000000000000400
(32476)               Write alu.WR2 = 00000000000f1fc7
(32476)               Write cu.Cnt = 038
(32476)               Write PHYSPG = 3c7
(32478) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32478)               Read Const[1] = 0000000000000000
(32478)               Write UREG = 000f1fc7
(32480) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32480)               Read Const[103] = 0000000000000001
(32482) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32482)               Read Const[103] = 0000000000000001
(32484) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32484)               Read Const[26] = 0000000000000400
(32484)               Write alu.WR2 = 00000000000f23c8
(32484)               Write cu.Cnt = 037
(32484)               Write PHYSPG = 3c8
(32486) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32486)               Read Const[1] = 0000000000000000
(32486)               Write UREG = 000f23c8
(32488) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32488)               Read Const[103] = 0000000000000001
(32490) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32490)               Read Const[103] = 0000000000000001
(32492) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32492)               Read Const[26] = 0000000000000400
(32492)               Write alu.WR2 = 00000000000f27c9
(32492)               Write cu.Cnt = 036
(32492)               Write PHYSPG = 3c9
(32494) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32494)               Read Const[1] = 0000000000000000
(32494)               Write UREG = 000f27c9
(32496) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32496)               Read Const[103] = 0000000000000001
(32498) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32498)               Read Const[103] = 0000000000000001
(32500) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32500)               Read Const[26] = 0000000000000400
(32500)               Write alu.WR2 = 00000000000f2bca
(32500)               Write cu.Cnt = 035
(32500)               Write PHYSPG = 3ca
(32502) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32502)               Read Const[1] = 0000000000000000
(32502)               Write UREG = 000f2bca
(32504) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32504)               Read Const[103] = 0000000000000001
(32506) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32506)               Read Const[103] = 0000000000000001
(32508) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32508)               Read Const[26] = 0000000000000400
(32508)               Write alu.WR2 = 00000000000f2fcb
(32508)               Write cu.Cnt = 034
(32508)               Write PHYSPG = 3cb
(32510) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32510)               Read Const[1] = 0000000000000000
(32510)               Write UREG = 000f2fcb
(32512) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32512)               Read Const[103] = 0000000000000001
(32514) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32514)               Read Const[103] = 0000000000000001
(32516) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32516)               Read Const[26] = 0000000000000400
(32516)               Write alu.WR2 = 00000000000f33cc
(32516)               Write cu.Cnt = 033
(32516)               Write PHYSPG = 3cc
(32518) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32518)               Read Const[1] = 0000000000000000
(32518)               Write UREG = 000f33cc
(32520) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32520)               Read Const[103] = 0000000000000001
(32522) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32522)               Read Const[103] = 0000000000000001
(32524) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32524)               Read Const[26] = 0000000000000400
(32524)               Write alu.WR2 = 00000000000f37cd
(32524)               Write cu.Cnt = 032
(32524)               Write PHYSPG = 3cd
(32526) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32526)               Read Const[1] = 0000000000000000
(32526)               Write UREG = 000f37cd
(32528) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32528)               Read Const[103] = 0000000000000001
(32530) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32530)               Read Const[103] = 0000000000000001
(32532) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32532)               Read Const[26] = 0000000000000400
(32532)               Write alu.WR2 = 00000000000f3bce
(32532)               Write cu.Cnt = 031
(32532)               Write PHYSPG = 3ce
(32534) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32534)               Read Const[1] = 0000000000000000
(32534)               Write UREG = 000f3bce
(32536) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32536)               Read Const[103] = 0000000000000001
(32538) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32538)               Read Const[103] = 0000000000000001
(32540) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32540)               Read Const[26] = 0000000000000400
(32540)               Write alu.WR2 = 00000000000f3fcf
(32540)               Write cu.Cnt = 030
(32540)               Write PHYSPG = 3cf
(32542) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32542)               Read Const[1] = 0000000000000000
(32542)               Write UREG = 000f3fcf
(32544) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32544)               Read Const[103] = 0000000000000001
(32546) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32546)               Read Const[103] = 0000000000000001
(32548) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32548)               Read Const[26] = 0000000000000400
(32548)               Write alu.WR2 = 00000000000f43d0
(32548)               Write cu.Cnt = 02f
(32548)               Write PHYSPG = 3d0
(32550) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32550)               Read Const[1] = 0000000000000000
(32550)               Write UREG = 000f43d0
(32552) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32552)               Read Const[103] = 0000000000000001
(32554) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32554)               Read Const[103] = 0000000000000001
(32556) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32556)               Read Const[26] = 0000000000000400
(32556)               Write alu.WR2 = 00000000000f47d1
(32556)               Write cu.Cnt = 02e
(32556)               Write PHYSPG = 3d1
(32558) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32558)               Read Const[1] = 0000000000000000
(32558)               Write UREG = 000f47d1
(32560) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32560)               Read Const[103] = 0000000000000001
(32562) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32562)               Read Const[103] = 0000000000000001
(32564) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32564)               Read Const[26] = 0000000000000400
(32564)               Write alu.WR2 = 00000000000f4bd2
(32564)               Write cu.Cnt = 02d
(32564)               Write PHYSPG = 3d2
(32566) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32566)               Read Const[1] = 0000000000000000
(32566)               Write UREG = 000f4bd2
(32568) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32568)               Read Const[103] = 0000000000000001
(32570) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32570)               Read Const[103] = 0000000000000001
(32572) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32572)               Read Const[26] = 0000000000000400
(32572)               Write alu.WR2 = 00000000000f4fd3
(32572)               Write cu.Cnt = 02c
(32572)               Write PHYSPG = 3d3
(32574) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32574)               Read Const[1] = 0000000000000000
(32574)               Write UREG = 000f4fd3
(32576) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32576)               Read Const[103] = 0000000000000001
(32578) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32578)               Read Const[103] = 0000000000000001
(32580) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32580)               Read Const[26] = 0000000000000400
(32580)               Write alu.WR2 = 00000000000f53d4
(32580)               Write cu.Cnt = 02b
(32580)               Write PHYSPG = 3d4
(32582) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32582)               Read Const[1] = 0000000000000000
(32582)               Write UREG = 000f53d4
(32584) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32584)               Read Const[103] = 0000000000000001
(32586) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32586)               Read Const[103] = 0000000000000001
(32588) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32588)               Read Const[26] = 0000000000000400
(32588)               Write alu.WR2 = 00000000000f57d5
(32588)               Write cu.Cnt = 02a
(32588)               Write PHYSPG = 3d5
(32590) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32590)               Read Const[1] = 0000000000000000
(32590)               Write UREG = 000f57d5
(32592) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32592)               Read Const[103] = 0000000000000001
(32594) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32594)               Read Const[103] = 0000000000000001
(32596) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32596)               Read Const[26] = 0000000000000400
(32596)               Write alu.WR2 = 00000000000f5bd6
(32596)               Write cu.Cnt = 029
(32596)               Write PHYSPG = 3d6
(32598) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32598)               Read Const[1] = 0000000000000000
(32598)               Write UREG = 000f5bd6
(32600) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32600)               Read Const[103] = 0000000000000001
(32602) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32602)               Read Const[103] = 0000000000000001
(32604) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32604)               Read Const[26] = 0000000000000400
(32604)               Write alu.WR2 = 00000000000f5fd7
(32604)               Write cu.Cnt = 028
(32604)               Write PHYSPG = 3d7
(32606) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32606)               Read Const[1] = 0000000000000000
(32606)               Write UREG = 000f5fd7
(32608) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32608)               Read Const[103] = 0000000000000001
(32610) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32610)               Read Const[103] = 0000000000000001
(32612) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32612)               Read Const[26] = 0000000000000400
(32612)               Write alu.WR2 = 00000000000f63d8
(32612)               Write cu.Cnt = 027
(32612)               Write PHYSPG = 3d8
(32614) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32614)               Read Const[1] = 0000000000000000
(32614)               Write UREG = 000f63d8
(32616) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32616)               Read Const[103] = 0000000000000001
(32618) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32618)               Read Const[103] = 0000000000000001
(32620) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32620)               Read Const[26] = 0000000000000400
(32620)               Write alu.WR2 = 00000000000f67d9
(32620)               Write cu.Cnt = 026
(32620)               Write PHYSPG = 3d9
(32622) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32622)               Read Const[1] = 0000000000000000
(32622)               Write UREG = 000f67d9
(32624) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32624)               Read Const[103] = 0000000000000001
(32626) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32626)               Read Const[103] = 0000000000000001
(32628) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32628)               Read Const[26] = 0000000000000400
(32628)               Write alu.WR2 = 00000000000f6bda
(32628)               Write cu.Cnt = 025
(32628)               Write PHYSPG = 3da
(32630) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32630)               Read Const[1] = 0000000000000000
(32630)               Write UREG = 000f6bda
(32632) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32632)               Read Const[103] = 0000000000000001
(32634) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32634)               Read Const[103] = 0000000000000001
(32636) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32636)               Read Const[26] = 0000000000000400
(32636)               Write alu.WR2 = 00000000000f6fdb
(32636)               Write cu.Cnt = 024
(32636)               Write PHYSPG = 3db
(32638) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32638)               Read Const[1] = 0000000000000000
(32638)               Write UREG = 000f6fdb
(32640) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32640)               Read Const[103] = 0000000000000001
(32642) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32642)               Read Const[103] = 0000000000000001
(32644) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32644)               Read Const[26] = 0000000000000400
(32644)               Write alu.WR2 = 00000000000f73dc
(32644)               Write cu.Cnt = 023
(32644)               Write PHYSPG = 3dc
(32646) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32646)               Read Const[1] = 0000000000000000
(32646)               Write UREG = 000f73dc
(32648) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32648)               Read Const[103] = 0000000000000001
(32650) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32650)               Read Const[103] = 0000000000000001
(32652) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32652)               Read Const[26] = 0000000000000400
(32652)               Write alu.WR2 = 00000000000f77dd
(32652)               Write cu.Cnt = 022
(32652)               Write PHYSPG = 3dd
(32654) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32654)               Read Const[1] = 0000000000000000
(32654)               Write UREG = 000f77dd
(32656) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32656)               Read Const[103] = 0000000000000001
(32658) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32658)               Read Const[103] = 0000000000000001
(32660) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32660)               Read Const[26] = 0000000000000400
(32660)               Write alu.WR2 = 00000000000f7bde
(32660)               Write cu.Cnt = 021
(32660)               Write PHYSPG = 3de
(32662) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32662)               Read Const[1] = 0000000000000000
(32662)               Write UREG = 000f7bde
(32664) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32664)               Read Const[103] = 0000000000000001
(32666) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32666)               Read Const[103] = 0000000000000001
(32668) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32668)               Read Const[26] = 0000000000000400
(32668)               Write alu.WR2 = 00000000000f7fdf
(32668)               Write cu.Cnt = 020
(32668)               Write PHYSPG = 3df
(32670) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32670)               Read Const[1] = 0000000000000000
(32670)               Write UREG = 000f7fdf
(32672) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32672)               Read Const[103] = 0000000000000001
(32674) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32674)               Read Const[103] = 0000000000000001
(32676) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32676)               Read Const[26] = 0000000000000400
(32676)               Write alu.WR2 = 00000000000f83e0
(32676)               Write cu.Cnt = 01f
(32676)               Write PHYSPG = 3e0
(32678) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32678)               Read Const[1] = 0000000000000000
(32678)               Write UREG = 000f83e0
(32680) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32680)               Read Const[103] = 0000000000000001
(32682) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32682)               Read Const[103] = 0000000000000001
(32684) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32684)               Read Const[26] = 0000000000000400
(32684)               Write alu.WR2 = 00000000000f87e1
(32684)               Write cu.Cnt = 01e
(32684)               Write PHYSPG = 3e1
(32686) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32686)               Read Const[1] = 0000000000000000
(32686)               Write UREG = 000f87e1
(32688) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32688)               Read Const[103] = 0000000000000001
(32690) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32690)               Read Const[103] = 0000000000000001
(32692) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32692)               Read Const[26] = 0000000000000400
(32692)               Write alu.WR2 = 00000000000f8be2
(32692)               Write cu.Cnt = 01d
(32692)               Write PHYSPG = 3e2
(32694) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32694)               Read Const[1] = 0000000000000000
(32694)               Write UREG = 000f8be2
(32696) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32696)               Read Const[103] = 0000000000000001
(32698) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32698)               Read Const[103] = 0000000000000001
(32700) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32700)               Read Const[26] = 0000000000000400
(32700)               Write alu.WR2 = 00000000000f8fe3
(32700)               Write cu.Cnt = 01c
(32700)               Write PHYSPG = 3e3
(32702) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32702)               Read Const[1] = 0000000000000000
(32702)               Write UREG = 000f8fe3
(32704) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32704)               Read Const[103] = 0000000000000001
(32706) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32706)               Read Const[103] = 0000000000000001
(32708) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32708)               Read Const[26] = 0000000000000400
(32708)               Write alu.WR2 = 00000000000f93e4
(32708)               Write cu.Cnt = 01b
(32708)               Write PHYSPG = 3e4
(32710) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32710)               Read Const[1] = 0000000000000000
(32710)               Write UREG = 000f93e4
(32712) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32712)               Read Const[103] = 0000000000000001
(32714) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32714)               Read Const[103] = 0000000000000001
(32716) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32716)               Read Const[26] = 0000000000000400
(32716)               Write alu.WR2 = 00000000000f97e5
(32716)               Write cu.Cnt = 01a
(32716)               Write PHYSPG = 3e5
(32718) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32718)               Read Const[1] = 0000000000000000
(32718)               Write UREG = 000f97e5
(32720) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32720)               Read Const[103] = 0000000000000001
(32722) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32722)               Read Const[103] = 0000000000000001
(32724) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32724)               Read Const[26] = 0000000000000400
(32724)               Write alu.WR2 = 00000000000f9be6
(32724)               Write cu.Cnt = 019
(32724)               Write PHYSPG = 3e6
(32726) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32726)               Read Const[1] = 0000000000000000
(32726)               Write UREG = 000f9be6
(32728) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32728)               Read Const[103] = 0000000000000001
(32730) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32730)               Read Const[103] = 0000000000000001
(32732) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32732)               Read Const[26] = 0000000000000400
(32732)               Write alu.WR2 = 00000000000f9fe7
(32732)               Write cu.Cnt = 018
(32732)               Write PHYSPG = 3e7
(32734) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32734)               Read Const[1] = 0000000000000000
(32734)               Write UREG = 000f9fe7
(32736) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32736)               Read Const[103] = 0000000000000001
(32738) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32738)               Read Const[103] = 0000000000000001
(32740) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32740)               Read Const[26] = 0000000000000400
(32740)               Write alu.WR2 = 00000000000fa3e8
(32740)               Write cu.Cnt = 017
(32740)               Write PHYSPG = 3e8
(32742) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32742)               Read Const[1] = 0000000000000000
(32742)               Write UREG = 000fa3e8
(32744) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32744)               Read Const[103] = 0000000000000001
(32746) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32746)               Read Const[103] = 0000000000000001
(32748) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32748)               Read Const[26] = 0000000000000400
(32748)               Write alu.WR2 = 00000000000fa7e9
(32748)               Write cu.Cnt = 016
(32748)               Write PHYSPG = 3e9
(32750) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32750)               Read Const[1] = 0000000000000000
(32750)               Write UREG = 000fa7e9
(32752) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32752)               Read Const[103] = 0000000000000001
(32754) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32754)               Read Const[103] = 0000000000000001
(32756) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32756)               Read Const[26] = 0000000000000400
(32756)               Write alu.WR2 = 00000000000fabea
(32756)               Write cu.Cnt = 015
(32756)               Write PHYSPG = 3ea
(32758) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32758)               Read Const[1] = 0000000000000000
(32758)               Write UREG = 000fabea
(32760) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32760)               Read Const[103] = 0000000000000001
(32762) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32762)               Read Const[103] = 0000000000000001
(32764) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32764)               Read Const[26] = 0000000000000400
(32764)               Write alu.WR2 = 00000000000fafeb
(32764)               Write cu.Cnt = 014
(32764)               Write PHYSPG = 3eb
(32766) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32766)               Read Const[1] = 0000000000000000
(32766)               Write UREG = 000fafeb
(32768) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32768)               Read Const[103] = 0000000000000001
(32770) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32770)               Read Const[103] = 0000000000000001
(32772) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32772)               Read Const[26] = 0000000000000400
(32772)               Write alu.WR2 = 00000000000fb3ec
(32772)               Write cu.Cnt = 013
(32772)               Write PHYSPG = 3ec
(32774) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32774)               Read Const[1] = 0000000000000000
(32774)               Write UREG = 000fb3ec
(32776) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32776)               Read Const[103] = 0000000000000001
(32778) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32778)               Read Const[103] = 0000000000000001
(32780) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32780)               Read Const[26] = 0000000000000400
(32780)               Write alu.WR2 = 00000000000fb7ed
(32780)               Write cu.Cnt = 012
(32780)               Write PHYSPG = 3ed
(32782) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32782)               Read Const[1] = 0000000000000000
(32782)               Write UREG = 000fb7ed
(32784) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32784)               Read Const[103] = 0000000000000001
(32786) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32786)               Read Const[103] = 0000000000000001
(32788) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32788)               Read Const[26] = 0000000000000400
(32788)               Write alu.WR2 = 00000000000fbbee
(32788)               Write cu.Cnt = 011
(32788)               Write PHYSPG = 3ee
(32790) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32790)               Read Const[1] = 0000000000000000
(32790)               Write UREG = 000fbbee
(32792) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32792)               Read Const[103] = 0000000000000001
(32794) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32794)               Read Const[103] = 0000000000000001
(32796) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32796)               Read Const[26] = 0000000000000400
(32796)               Write alu.WR2 = 00000000000fbfef
(32796)               Write cu.Cnt = 010
(32796)               Write PHYSPG = 3ef
(32798) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32798)               Read Const[1] = 0000000000000000
(32798)               Write UREG = 000fbfef
(32800) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32800)               Read Const[103] = 0000000000000001
(32802) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32802)               Read Const[103] = 0000000000000001
(32804) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32804)               Read Const[26] = 0000000000000400
(32804)               Write alu.WR2 = 00000000000fc3f0
(32804)               Write cu.Cnt = 00f
(32804)               Write PHYSPG = 3f0
(32806) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32806)               Read Const[1] = 0000000000000000
(32806)               Write UREG = 000fc3f0
(32808) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32808)               Read Const[103] = 0000000000000001
(32810) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32810)               Read Const[103] = 0000000000000001
(32812) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32812)               Read Const[26] = 0000000000000400
(32812)               Write alu.WR2 = 00000000000fc7f1
(32812)               Write cu.Cnt = 00e
(32812)               Write PHYSPG = 3f1
(32814) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32814)               Read Const[1] = 0000000000000000
(32814)               Write UREG = 000fc7f1
(32816) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32816)               Read Const[103] = 0000000000000001
(32818) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32818)               Read Const[103] = 0000000000000001
(32820) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32820)               Read Const[26] = 0000000000000400
(32820)               Write alu.WR2 = 00000000000fcbf2
(32820)               Write cu.Cnt = 00d
(32820)               Write PHYSPG = 3f2
(32822) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32822)               Read Const[1] = 0000000000000000
(32822)               Write UREG = 000fcbf2
(32824) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32824)               Read Const[103] = 0000000000000001
(32826) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32826)               Read Const[103] = 0000000000000001
(32828) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32828)               Read Const[26] = 0000000000000400
(32828)               Write alu.WR2 = 00000000000fcff3
(32828)               Write cu.Cnt = 00c
(32828)               Write PHYSPG = 3f3
(32830) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32830)               Read Const[1] = 0000000000000000
(32830)               Write UREG = 000fcff3
(32832) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32832)               Read Const[103] = 0000000000000001
(32834) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32834)               Read Const[103] = 0000000000000001
(32836) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32836)               Read Const[26] = 0000000000000400
(32836)               Write alu.WR2 = 00000000000fd3f4
(32836)               Write cu.Cnt = 00b
(32836)               Write PHYSPG = 3f4
(32838) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32838)               Read Const[1] = 0000000000000000
(32838)               Write UREG = 000fd3f4
(32840) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32840)               Read Const[103] = 0000000000000001
(32842) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32842)               Read Const[103] = 0000000000000001
(32844) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32844)               Read Const[26] = 0000000000000400
(32844)               Write alu.WR2 = 00000000000fd7f5
(32844)               Write cu.Cnt = 00a
(32844)               Write PHYSPG = 3f5
(32846) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32846)               Read Const[1] = 0000000000000000
(32846)               Write UREG = 000fd7f5
(32848) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32848)               Read Const[103] = 0000000000000001
(32850) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32850)               Read Const[103] = 0000000000000001
(32852) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32852)               Read Const[26] = 0000000000000400
(32852)               Write alu.WR2 = 00000000000fdbf6
(32852)               Write cu.Cnt = 009
(32852)               Write PHYSPG = 3f6
(32854) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32854)               Read Const[1] = 0000000000000000
(32854)               Write UREG = 000fdbf6
(32856) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32856)               Read Const[103] = 0000000000000001
(32858) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32858)               Read Const[103] = 0000000000000001
(32860) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32860)               Read Const[26] = 0000000000000400
(32860)               Write alu.WR2 = 00000000000fdff7
(32860)               Write cu.Cnt = 008
(32860)               Write PHYSPG = 3f7
(32862) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32862)               Read Const[1] = 0000000000000000
(32862)               Write UREG = 000fdff7
(32864) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32864)               Read Const[103] = 0000000000000001
(32866) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32866)               Read Const[103] = 0000000000000001
(32868) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32868)               Read Const[26] = 0000000000000400
(32868)               Write alu.WR2 = 00000000000fe3f8
(32868)               Write cu.Cnt = 007
(32868)               Write PHYSPG = 3f8
(32870) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32870)               Read Const[1] = 0000000000000000
(32870)               Write UREG = 000fe3f8
(32872) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32872)               Read Const[103] = 0000000000000001
(32874) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32874)               Read Const[103] = 0000000000000001
(32876) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32876)               Read Const[26] = 0000000000000400
(32876)               Write alu.WR2 = 00000000000fe7f9
(32876)               Write cu.Cnt = 006
(32876)               Write PHYSPG = 3f9
(32878) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32878)               Read Const[1] = 0000000000000000
(32878)               Write UREG = 000fe7f9
(32880) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32880)               Read Const[103] = 0000000000000001
(32882) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32882)               Read Const[103] = 0000000000000001
(32884) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32884)               Read Const[26] = 0000000000000400
(32884)               Write alu.WR2 = 00000000000febfa
(32884)               Write cu.Cnt = 005
(32884)               Write PHYSPG = 3fa
(32886) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32886)               Read Const[1] = 0000000000000000
(32886)               Write UREG = 000febfa
(32888) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32888)               Read Const[103] = 0000000000000001
(32890) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32890)               Read Const[103] = 0000000000000001
(32892) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32892)               Read Const[26] = 0000000000000400
(32892)               Write alu.WR2 = 00000000000feffb
(32892)               Write cu.Cnt = 004
(32892)               Write PHYSPG = 3fb
(32894) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32894)               Read Const[1] = 0000000000000000
(32894)               Write UREG = 000feffb
(32896) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32896)               Read Const[103] = 0000000000000001
(32898) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32898)               Read Const[103] = 0000000000000001
(32900) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32900)               Read Const[26] = 0000000000000400
(32900)               Write alu.WR2 = 00000000000ff3fc
(32900)               Write cu.Cnt = 003
(32900)               Write PHYSPG = 3fc
(32902) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32902)               Read Const[1] = 0000000000000000
(32902)               Write UREG = 000ff3fc
(32904) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32904)               Read Const[103] = 0000000000000001
(32906) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32906)               Read Const[103] = 0000000000000001
(32908) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32908)               Read Const[26] = 0000000000000400
(32908)               Write alu.WR2 = 00000000000ff7fd
(32908)               Write cu.Cnt = 002
(32908)               Write PHYSPG = 3fd
(32910) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32910)               Read Const[1] = 0000000000000000
(32910)               Write UREG = 000ff7fd
(32912) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32912)               Read Const[103] = 0000000000000001
(32914) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32914)               Read Const[103] = 0000000000000001
(32916) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32916)               Read Const[26] = 0000000000000400
(32916)               Write alu.WR2 = 00000000000ffbfe
(32916)               Write cu.Cnt = 001
(32916)               Write PHYSPG = 3fe
(32918) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32918)               Read Const[1] = 0000000000000000
(32918)               Write UREG = 000ffbfe
(32920) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32920)               Read Const[103] = 0000000000000001
(32922) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32922)               Read Const[103] = 0000000000000001
(32924) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32924)               Read Const[26] = 0000000000000400
(32924)               Write alu.WR2 = 00000000000fffff
(32924)               Write cu.Cnt = 000
(32924)               Write PHYSPG = 3ff
(32926) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(32926)               Read Const[1] = 0000000000000000
(32926)               Write UREG = 000fffff
(32928) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(32928)               Read Const[103] = 0000000000000001
(32930) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(32930)               Read Const[103] = 0000000000000001
(32932) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(32932)               Read Const[26] = 0000000000000400
(32932)               Write alu.WR2 = 0000000000100400
(32932)               Write cu.SP = 0
(32932)               Write PHYSPG = 001
(32934) 657: cjpp 651 map=PE stopc=/NZ cond=CT
(32936) 658: cont 1a5 ALU alus=DZ stopc=YTOM dsrc=PROM CSM mnsa=MP modnm=RR ydst=CNT CEM WEM ddev=STATUS WRD ffcnt=CLRTKK
(32936)               Read Const[421] = 0000000003c7f000
(32936)               Write alu.MSR = 0000
(32936)               Write RR = 03c7f000
(32936)               Write TKK = 0
(32936)               Write RR[31] = 03c7f000
(32938) 659: cont 0e5 ALU alus=DZ H alud=B rb=WR1 ci=CI1 dsrc=PROM ydst=ADRREG
(32938)               Read Const[229] = 00000000fff80840
(32938)               Write alu.WR1 = 00000000fff80841
(32938)               Write UREG = fff80841
(32940) 65a: cont 05a ALU alus=DZ dsrc=PROM ydev=PSMEM WRY ffcnt=CLRCT
(32940)               Read Const[90] = 00000000000003ff
(32940) *** ffcnt=CLRCT not implemented yet!
(32940)               Write Page[514] = 003ff
(32942) 65b: cjs  44e map=PE ydst=CCLR ffcnt=CLRINT
(32942) *** ffcnt=CLRINT not implemented yet!
(32942)               Write cu.SP = 1
(32942)               Write cu.Stack1 = 65c
(32944) 44e: cont 0c5 alus=DZ alud=B rb=WR5 dsrc=PROM
(32944)               Read Const[197] = 0000000000b000b0
(32944)               Write alu.WR5 = xxxxxxxx00b000b0
(32946) 44f: cont     ALU alus=ZA ra=WR5 dsrc=WT ddev=CTIME IOMP ffcnt=3
(32948) 450: cont     ALU alus=ZA ra=WR5 dsrc=WT ddev=CTIME WRD IOMP ffcnt=3
(32948)               Write timer.Ctl2 = 30
(32950) 451: push 001 map=PE ALU alus=ZA ra=WR5 dsrc=WT ddev=CTIME IOMP ffcnt=3
(32950)               Write cu.SP = 2
(32950)               Write cu.Cnt = 001
(32950)               Write cu.Stack2 = 452
(32952) 452: rfct
(32952)               Write cu.Cnt = 000
(32954) 452: rfct
(32954)               Write cu.SP = 1
(32956) 453: cont     ALU alus=DZ func=AND dsrc=WT ddev=CTIME IOMP ffcnt=2
(32958) 454: ldct 851 map=PE ALU alus=DZ func=AND dsrc=WT ddev=CTIME WRD IOMP ffcnt=2
(32958)               Write cu.Cnt = 851
(32958)               Write timer.Reload2 = xx00
(32960) 455: cont     ALU alus=DZ func=AND dsrc=WT ddev=CTIME IOMP ffcnt=2
(32962) 456: crtn     ffcnt=CLRCTT
(32962) *** ffcnt=CLRCTT not implemented yet!
(32962)               Write cu.SP = 0
(32964) 65c: cont 1a8 ALU alus=DA ra=WR1 dsrc=PROM ydst=ADRREG
(32964)               Read Const[424] = 0000000000000000
(32966) 65d: cont     alus=DZ H alud=B rb=WR1 dsrc=PROM arbi=DRD ECB WRB bra=RG0 ydev=PHYSAD
(32966)               Read Const[0] = 0000000000000001
(32966)               Write alu.WR1 = 0000000000000001
(32966)               Write PHYSPG = 000
(32966)               Write ARBOPC = 9 (DRD)
(32966)               Write PageUsed[0] = 1
(32966)               Write bus.RG0 = 0000000000000041
(32968) 65e: cont     ALU alus=DA ra=WR1 H alud=BA rb=WR2 dsrc=SHIFT shf=LOG pshf=-4 MPS
(32968)               Write alu.WR2 = 0000000000000011
(32970) 65f: cont     ALU alus=DZ ra=WR1 H alud=BA rb=WR1 dsrc=SHIFT shf=LOG pshf=-3 MPS
(32970)               Write alu.WR1 = 0000000000000008
(32970)               Memory Load [00041] = xx:00000000000000a2
(32970)               Write bus.RG2 = xx:00000000000000a2
(32972) 660: cont     alus=AB ra=WR1 H alud=B rb=WR2
(32972)               Write alu.WR2 = 0000000000000019
(32974) 661: push 12f alus=DA ra=WR2 H alud=B rb=WR2 dsrc=PROM ICC
(32974)               Read Const[303] = 0000000000000089
(32974)               Write alu.WR2 = 00000000000000a2
(32974)               Write cu.SP = 1
(32974)               Write cu.Stack1 = 662
(32976) 662: loop 1aa alus=DZ H alud=B rb=A dsrc=PROM cond=ARBRDY
(32976)               Read Const[426] = 0000000003e41000
(32976)               Write alu.A = 0000000003e41000
(32976)               Write cu.SP = 0
(32978) 663: cont     alus=DA ra=WR2 func=EXOR H CEN ECA ara=RG2
(32978)               Write alu.uSR = 1000
(32980) 664: cjp  664 map=PE stopc=/NZ ffcnt=CLREI cond=CT
(32982) 665: cont 1a6 ALU alus=DZ H alud=B rb=PC dsrc=PROM ydst=ADRREG
(32982)               Read Const[422] = 00000000fff80860
(32982)               Write alu.PC = 00000000fff80860
(32982)               Write UREG = fff80860
(32984) *** Arbiter op=BIRD not implemented yet!
(32984) 666: push 84b map=PE arbi=BIRD ydev=PHYSAD
(32984)               Write cu.SP = 1
(32984)               Write cu.Cnt = 84b
(32984)               Write cu.Stack1 = 667
(32984)               Write ARBOPC = f (BIRD)
(32986) 667: loop 00b alus=DZ H alud=B rb=BYTE dsrc=PROM cond=ARBRDY
(32986)               Read Const[11] = 00000000000000ff
(32986)               Write alu.BYTE = 00000000000000ff
(32986)               Write cu.SP = 0
(32986)               Write bus.RG3 = 00:00000000000000a2
(32988) 668: cont     ALU alus=DZ H alud=B rb=INTR ECB WRB bra=RG3 ECA ara=RG2
(32988)               Write alu.INTR = 00000000000000a2
(32990) *** Arbiter op=BICLR not implemented yet!
(32990) 669: cont 007 alus=DZ H alud=B rb=HALF dsrc=PROM arbi=BICLR ydev=PHYSAD ffcnt=CLRTR1
(32990)               Read Const[7] = 00000000ffffffff
(32990)               Write alu.HALF = 00000000ffffffff
(32990)               Write ARBOPC = e (BICLR)
(32992) 66a: jrp  66a map=PE ICC ffcnt=SETEI cond=ARBRDY
(32992)               Write RR = 03c5f000
(32994) 84b: cont     arbi=FETCH ECB WRB bra=RG0 ydev=PHYSAD
(32994)               Write ARBOPC = 8 (FETCH)
(32994)               Write bus.RG0 = 0000000000000060
(32996) 84c: cjp  84c map=PE ICC cond=ARBRDY
(32998) 84c: cjp  84c map=PE ICC cond=ARBRDY
(32998)               Memory Fetch [00060] = xx:0188090000000000
(32998)               Write bus.RG1 = xx:0188090000000000
(33000) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33002) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33004) 84d: cjp  846 map=PE ISE ffcnt=SETTR1
(33004) 80860 00060: 01880900 jmp 80900
(33006) 846: cjp      map=ME alus=DZ alud=Q dsrc=COMA LETC
(33006)               Write alu.Q = xxxxxxxxfff80900
(33008) 10b: cjp  854 map=PE alus=DQ alud=Q CSM mnsa=IRA
(33010) 854: cjp  849 map=PE alus=ZQ alud=B rb=DADR ffcnt=CLRTKK cond=EMLRG
(33010)               Write alu.DADR = xxxxxxxxfff80900
(33012) 855: cont     alus=ZA ra=PC alud=B rb=PCCP ISE ddev=CLRCD ffcnt=SETJMP
(33012)               Write alu.PCCP = xxxxxxxxfff80860
(33012)               Write RR = 23c5f000
(33014) 856: cjp  84b map=PE ALU alus=ZQ alud=B rb=PC ydst=ADRREG ffcnt=CLRTR1
(33014)               Write alu.PC = 00000000fff80900
(33014)               Write UREG = fff80900
(33016) 84b: cont     arbi=FETCH ECB WRB bra=RG0 ydev=PHYSAD
(33016)               Write bus.RG0 = 0000000000000100
(33018) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33020) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33020)               Memory Fetch [00100] = xx:xxxxxxxxxxxxxxxx
(33020)               Write bus.RG1 = xx:xxxxxxxxxxxxxxxx
(33022) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33024) 84c: cjp  84c map=PE ICC cond=ARBRDY
(33026) 84d: cjp  846 map=PE ISE ffcnt=SETTR1
(33026) 80900 00100: xxxxxxxx *** Unknown
(33028) 846: cjp      map=ME alus=DZ alud=Q dsrc=COMA LETC
(33028)               Write alu.Q = xxxxxxxxxxxxxxxx
(33028) *** Unknown state: cpu.opcode=xxxxxxxxxxxxxxxxxxxxxxxxxxxx

----- Fatal Error! -----
```
