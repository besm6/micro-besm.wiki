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
(1002) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1002)               Read Const[26] = 0000000000000400
(1002)               Write alu.WR2 = 000000000001ac6b
(1002)               Write cu.Cnt = 394
(1002)               Write PHYSPG = 06b
(1004) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1004)               Read Const[1] = 0000000000000000
(1004)               Write UREG = 0001ac6b
(1004)               Write PageReprio[107] = 0
(1006) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1006)               Read Const[103] = 0000000000000001
(1008) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1008)               Read Const[103] = 0000000000000001
(1010) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1010)               Read Const[26] = 0000000000000400
(1010)               Write alu.WR2 = 000000000001b06c
(1010)               Write cu.Cnt = 393
(1010)               Write PHYSPG = 06c
(1012) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1012)               Read Const[1] = 0000000000000000
(1012)               Write UREG = 0001b06c
(1012)               Write PageReprio[108] = 0
(1014) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1014)               Read Const[103] = 0000000000000001
(1016) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1016)               Read Const[103] = 0000000000000001
(1018) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1018)               Read Const[26] = 0000000000000400
(1018)               Write alu.WR2 = 000000000001b46d
(1018)               Write cu.Cnt = 392
(1018)               Write PHYSPG = 06d
(1020) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1020)               Read Const[1] = 0000000000000000
(1020)               Write UREG = 0001b46d
(1020)               Write PageReprio[109] = 0
(1022) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1022)               Read Const[103] = 0000000000000001
(1024) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1024)               Read Const[103] = 0000000000000001
(1026) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1026)               Read Const[26] = 0000000000000400
(1026)               Write alu.WR2 = 000000000001b86e
(1026)               Write cu.Cnt = 391
(1026)               Write PHYSPG = 06e
(1028) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1028)               Read Const[1] = 0000000000000000
(1028)               Write UREG = 0001b86e
(1028)               Write PageReprio[110] = 0
(1030) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1030)               Read Const[103] = 0000000000000001
(1032) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1032)               Read Const[103] = 0000000000000001
(1034) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1034)               Read Const[26] = 0000000000000400
(1034)               Write alu.WR2 = 000000000001bc6f
(1034)               Write cu.Cnt = 390
(1034)               Write PHYSPG = 06f
(1036) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1036)               Read Const[1] = 0000000000000000
(1036)               Write UREG = 0001bc6f
(1036)               Write PageReprio[111] = 0
(1038) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1038)               Read Const[103] = 0000000000000001
(1040) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1040)               Read Const[103] = 0000000000000001
(1042) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1042)               Read Const[26] = 0000000000000400
(1042)               Write alu.WR2 = 000000000001c070
(1042)               Write cu.Cnt = 38f
(1042)               Write PHYSPG = 070
(1044) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1044)               Read Const[1] = 0000000000000000
(1044)               Write UREG = 0001c070
(1044)               Write PageReprio[112] = 0
(1046) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1046)               Read Const[103] = 0000000000000001
(1048) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1048)               Read Const[103] = 0000000000000001
(1050) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1050)               Read Const[26] = 0000000000000400
(1050)               Write alu.WR2 = 000000000001c471
(1050)               Write cu.Cnt = 38e
(1050)               Write PHYSPG = 071
(1052) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1052)               Read Const[1] = 0000000000000000
(1052)               Write UREG = 0001c471
(1052)               Write PageReprio[113] = 0
(1054) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1054)               Read Const[103] = 0000000000000001
(1056) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1056)               Read Const[103] = 0000000000000001
(1058) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1058)               Read Const[26] = 0000000000000400
(1058)               Write alu.WR2 = 000000000001c872
(1058)               Write cu.Cnt = 38d
(1058)               Write PHYSPG = 072
(1060) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1060)               Read Const[1] = 0000000000000000
(1060)               Write UREG = 0001c872
(1060)               Write PageReprio[114] = 0
(1062) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1062)               Read Const[103] = 0000000000000001
(1064) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1064)               Read Const[103] = 0000000000000001
(1066) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1066)               Read Const[26] = 0000000000000400
(1066)               Write alu.WR2 = 000000000001cc73
(1066)               Write cu.Cnt = 38c
(1066)               Write PHYSPG = 073
(1068) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1068)               Read Const[1] = 0000000000000000
(1068)               Write UREG = 0001cc73
(1068)               Write PageReprio[115] = 0
(1070) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1070)               Read Const[103] = 0000000000000001
(1072) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1072)               Read Const[103] = 0000000000000001
(1074) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1074)               Read Const[26] = 0000000000000400
(1074)               Write alu.WR2 = 000000000001d074
(1074)               Write cu.Cnt = 38b
(1074)               Write PHYSPG = 074
(1076) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1076)               Read Const[1] = 0000000000000000
(1076)               Write UREG = 0001d074
(1076)               Write PageReprio[116] = 0
(1078) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1078)               Read Const[103] = 0000000000000001
(1080) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1080)               Read Const[103] = 0000000000000001
(1082) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1082)               Read Const[26] = 0000000000000400
(1082)               Write alu.WR2 = 000000000001d475
(1082)               Write cu.Cnt = 38a
(1082)               Write PHYSPG = 075
(1084) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1084)               Read Const[1] = 0000000000000000
(1084)               Write UREG = 0001d475
(1084)               Write PageReprio[117] = 0
(1086) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1086)               Read Const[103] = 0000000000000001
(1088) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1088)               Read Const[103] = 0000000000000001
(1090) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1090)               Read Const[26] = 0000000000000400
(1090)               Write alu.WR2 = 000000000001d876
(1090)               Write cu.Cnt = 389
(1090)               Write PHYSPG = 076
(1092) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1092)               Read Const[1] = 0000000000000000
(1092)               Write UREG = 0001d876
(1092)               Write PageReprio[118] = 0
(1094) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1094)               Read Const[103] = 0000000000000001
(1096) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1096)               Read Const[103] = 0000000000000001
(1098) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1098)               Read Const[26] = 0000000000000400
(1098)               Write alu.WR2 = 000000000001dc77
(1098)               Write cu.Cnt = 388
(1098)               Write PHYSPG = 077
(1100) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1100)               Read Const[1] = 0000000000000000
(1100)               Write UREG = 0001dc77
(1100)               Write PageReprio[119] = 0
(1102) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1102)               Read Const[103] = 0000000000000001
(1104) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1104)               Read Const[103] = 0000000000000001
(1106) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1106)               Read Const[26] = 0000000000000400
(1106)               Write alu.WR2 = 000000000001e078
(1106)               Write cu.Cnt = 387
(1106)               Write PHYSPG = 078
(1108) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1108)               Read Const[1] = 0000000000000000
(1108)               Write UREG = 0001e078
(1108)               Write PageReprio[120] = 0
(1110) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1110)               Read Const[103] = 0000000000000001
(1112) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1112)               Read Const[103] = 0000000000000001
(1114) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1114)               Read Const[26] = 0000000000000400
(1114)               Write alu.WR2 = 000000000001e479
(1114)               Write cu.Cnt = 386
(1114)               Write PHYSPG = 079
(1116) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1116)               Read Const[1] = 0000000000000000
(1116)               Write UREG = 0001e479
(1116)               Write PageReprio[121] = 0
(1118) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1118)               Read Const[103] = 0000000000000001
(1120) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1120)               Read Const[103] = 0000000000000001
(1122) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1122)               Read Const[26] = 0000000000000400
(1122)               Write alu.WR2 = 000000000001e87a
(1122)               Write cu.Cnt = 385
(1122)               Write PHYSPG = 07a
(1124) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1124)               Read Const[1] = 0000000000000000
(1124)               Write UREG = 0001e87a
(1124)               Write PageReprio[122] = 0
(1126) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1126)               Read Const[103] = 0000000000000001
(1128) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1128)               Read Const[103] = 0000000000000001
(1130) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1130)               Read Const[26] = 0000000000000400
(1130)               Write alu.WR2 = 000000000001ec7b
(1130)               Write cu.Cnt = 384
(1130)               Write PHYSPG = 07b
(1132) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1132)               Read Const[1] = 0000000000000000
(1132)               Write UREG = 0001ec7b
(1132)               Write PageReprio[123] = 0
(1134) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1134)               Read Const[103] = 0000000000000001
(1136) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1136)               Read Const[103] = 0000000000000001
(1138) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1138)               Read Const[26] = 0000000000000400
(1138)               Write alu.WR2 = 000000000001f07c
(1138)               Write cu.Cnt = 383
(1138)               Write PHYSPG = 07c
(1140) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1140)               Read Const[1] = 0000000000000000
(1140)               Write UREG = 0001f07c
(1140)               Write PageReprio[124] = 0
(1142) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1142)               Read Const[103] = 0000000000000001
(1144) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1144)               Read Const[103] = 0000000000000001
(1146) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1146)               Read Const[26] = 0000000000000400
(1146)               Write alu.WR2 = 000000000001f47d
(1146)               Write cu.Cnt = 382
(1146)               Write PHYSPG = 07d
(1148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1148)               Read Const[1] = 0000000000000000
(1148)               Write UREG = 0001f47d
(1148)               Write PageReprio[125] = 0
(1150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1150)               Read Const[103] = 0000000000000001
(1152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1152)               Read Const[103] = 0000000000000001
(1154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1154)               Read Const[26] = 0000000000000400
(1154)               Write alu.WR2 = 000000000001f87e
(1154)               Write cu.Cnt = 381
(1154)               Write PHYSPG = 07e
(1156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1156)               Read Const[1] = 0000000000000000
(1156)               Write UREG = 0001f87e
(1156)               Write PageReprio[126] = 0
(1158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1158)               Read Const[103] = 0000000000000001
(1160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1160)               Read Const[103] = 0000000000000001
(1162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1162)               Read Const[26] = 0000000000000400
(1162)               Write alu.WR2 = 000000000001fc7f
(1162)               Write cu.Cnt = 380
(1162)               Write PHYSPG = 07f
(1164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1164)               Read Const[1] = 0000000000000000
(1164)               Write UREG = 0001fc7f
(1164)               Write PageReprio[127] = 0
(1166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1166)               Read Const[103] = 0000000000000001
(1168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1168)               Read Const[103] = 0000000000000001
(1170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1170)               Read Const[26] = 0000000000000400
(1170)               Write alu.WR2 = 0000000000020080
(1170)               Write cu.Cnt = 37f
(1170)               Write PHYSPG = 080
(1172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1172)               Read Const[1] = 0000000000000000
(1172)               Write UREG = 00020080
(1172)               Write PageReprio[128] = 0
(1174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1174)               Read Const[103] = 0000000000000001
(1176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1176)               Read Const[103] = 0000000000000001
(1178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1178)               Read Const[26] = 0000000000000400
(1178)               Write alu.WR2 = 0000000000020481
(1178)               Write cu.Cnt = 37e
(1178)               Write PHYSPG = 081
(1180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1180)               Read Const[1] = 0000000000000000
(1180)               Write UREG = 00020481
(1180)               Write PageReprio[129] = 0
(1182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1182)               Read Const[103] = 0000000000000001
(1184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1184)               Read Const[103] = 0000000000000001
(1186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1186)               Read Const[26] = 0000000000000400
(1186)               Write alu.WR2 = 0000000000020882
(1186)               Write cu.Cnt = 37d
(1186)               Write PHYSPG = 082
(1188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1188)               Read Const[1] = 0000000000000000
(1188)               Write UREG = 00020882
(1188)               Write PageReprio[130] = 0
(1190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1190)               Read Const[103] = 0000000000000001
(1192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1192)               Read Const[103] = 0000000000000001
(1194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1194)               Read Const[26] = 0000000000000400
(1194)               Write alu.WR2 = 0000000000020c83
(1194)               Write cu.Cnt = 37c
(1194)               Write PHYSPG = 083
(1196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1196)               Read Const[1] = 0000000000000000
(1196)               Write UREG = 00020c83
(1196)               Write PageReprio[131] = 0
(1198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1198)               Read Const[103] = 0000000000000001
(1200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1200)               Read Const[103] = 0000000000000001
(1202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1202)               Read Const[26] = 0000000000000400
(1202)               Write alu.WR2 = 0000000000021084
(1202)               Write cu.Cnt = 37b
(1202)               Write PHYSPG = 084
(1204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1204)               Read Const[1] = 0000000000000000
(1204)               Write UREG = 00021084
(1204)               Write PageReprio[132] = 0
(1206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1206)               Read Const[103] = 0000000000000001
(1208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1208)               Read Const[103] = 0000000000000001
(1210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1210)               Read Const[26] = 0000000000000400
(1210)               Write alu.WR2 = 0000000000021485
(1210)               Write cu.Cnt = 37a
(1210)               Write PHYSPG = 085
(1212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1212)               Read Const[1] = 0000000000000000
(1212)               Write UREG = 00021485
(1212)               Write PageReprio[133] = 0
(1214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1214)               Read Const[103] = 0000000000000001
(1216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1216)               Read Const[103] = 0000000000000001
(1218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1218)               Read Const[26] = 0000000000000400
(1218)               Write alu.WR2 = 0000000000021886
(1218)               Write cu.Cnt = 379
(1218)               Write PHYSPG = 086
(1220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1220)               Read Const[1] = 0000000000000000
(1220)               Write UREG = 00021886
(1220)               Write PageReprio[134] = 0
(1222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1222)               Read Const[103] = 0000000000000001
(1224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1224)               Read Const[103] = 0000000000000001
(1226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1226)               Read Const[26] = 0000000000000400
(1226)               Write alu.WR2 = 0000000000021c87
(1226)               Write cu.Cnt = 378
(1226)               Write PHYSPG = 087
(1228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1228)               Read Const[1] = 0000000000000000
(1228)               Write UREG = 00021c87
(1228)               Write PageReprio[135] = 0
(1230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1230)               Read Const[103] = 0000000000000001
(1232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1232)               Read Const[103] = 0000000000000001
(1234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1234)               Read Const[26] = 0000000000000400
(1234)               Write alu.WR2 = 0000000000022088
(1234)               Write cu.Cnt = 377
(1234)               Write PHYSPG = 088
(1236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1236)               Read Const[1] = 0000000000000000
(1236)               Write UREG = 00022088
(1236)               Write PageReprio[136] = 0
(1238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1238)               Read Const[103] = 0000000000000001
(1240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1240)               Read Const[103] = 0000000000000001
(1242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1242)               Read Const[26] = 0000000000000400
(1242)               Write alu.WR2 = 0000000000022489
(1242)               Write cu.Cnt = 376
(1242)               Write PHYSPG = 089
(1244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1244)               Read Const[1] = 0000000000000000
(1244)               Write UREG = 00022489
(1244)               Write PageReprio[137] = 0
(1246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1246)               Read Const[103] = 0000000000000001
(1248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1248)               Read Const[103] = 0000000000000001
(1250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1250)               Read Const[26] = 0000000000000400
(1250)               Write alu.WR2 = 000000000002288a
(1250)               Write cu.Cnt = 375
(1250)               Write PHYSPG = 08a
(1252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1252)               Read Const[1] = 0000000000000000
(1252)               Write UREG = 0002288a
(1252)               Write PageReprio[138] = 0
(1254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1254)               Read Const[103] = 0000000000000001
(1256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1256)               Read Const[103] = 0000000000000001
(1258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1258)               Read Const[26] = 0000000000000400
(1258)               Write alu.WR2 = 0000000000022c8b
(1258)               Write cu.Cnt = 374
(1258)               Write PHYSPG = 08b
(1260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1260)               Read Const[1] = 0000000000000000
(1260)               Write UREG = 00022c8b
(1260)               Write PageReprio[139] = 0
(1262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1262)               Read Const[103] = 0000000000000001
(1264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1264)               Read Const[103] = 0000000000000001
(1266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1266)               Read Const[26] = 0000000000000400
(1266)               Write alu.WR2 = 000000000002308c
(1266)               Write cu.Cnt = 373
(1266)               Write PHYSPG = 08c
(1268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1268)               Read Const[1] = 0000000000000000
(1268)               Write UREG = 0002308c
(1268)               Write PageReprio[140] = 0
(1270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1270)               Read Const[103] = 0000000000000001
(1272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1272)               Read Const[103] = 0000000000000001
(1274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1274)               Read Const[26] = 0000000000000400
(1274)               Write alu.WR2 = 000000000002348d
(1274)               Write cu.Cnt = 372
(1274)               Write PHYSPG = 08d
(1276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1276)               Read Const[1] = 0000000000000000
(1276)               Write UREG = 0002348d
(1276)               Write PageReprio[141] = 0
(1278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1278)               Read Const[103] = 0000000000000001
(1280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1280)               Read Const[103] = 0000000000000001
(1282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1282)               Read Const[26] = 0000000000000400
(1282)               Write alu.WR2 = 000000000002388e
(1282)               Write cu.Cnt = 371
(1282)               Write PHYSPG = 08e
(1284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1284)               Read Const[1] = 0000000000000000
(1284)               Write UREG = 0002388e
(1284)               Write PageReprio[142] = 0
(1286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1286)               Read Const[103] = 0000000000000001
(1288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1288)               Read Const[103] = 0000000000000001
(1290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1290)               Read Const[26] = 0000000000000400
(1290)               Write alu.WR2 = 0000000000023c8f
(1290)               Write cu.Cnt = 370
(1290)               Write PHYSPG = 08f
(1292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1292)               Read Const[1] = 0000000000000000
(1292)               Write UREG = 00023c8f
(1292)               Write PageReprio[143] = 0
(1294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1294)               Read Const[103] = 0000000000000001
(1296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1296)               Read Const[103] = 0000000000000001
(1298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1298)               Read Const[26] = 0000000000000400
(1298)               Write alu.WR2 = 0000000000024090
(1298)               Write cu.Cnt = 36f
(1298)               Write PHYSPG = 090
(1300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1300)               Read Const[1] = 0000000000000000
(1300)               Write UREG = 00024090
(1300)               Write PageReprio[144] = 0
(1302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1302)               Read Const[103] = 0000000000000001
(1304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1304)               Read Const[103] = 0000000000000001
(1306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1306)               Read Const[26] = 0000000000000400
(1306)               Write alu.WR2 = 0000000000024491
(1306)               Write cu.Cnt = 36e
(1306)               Write PHYSPG = 091
(1308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1308)               Read Const[1] = 0000000000000000
(1308)               Write UREG = 00024491
(1308)               Write PageReprio[145] = 0
(1310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1310)               Read Const[103] = 0000000000000001
(1312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1312)               Read Const[103] = 0000000000000001
(1314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1314)               Read Const[26] = 0000000000000400
(1314)               Write alu.WR2 = 0000000000024892
(1314)               Write cu.Cnt = 36d
(1314)               Write PHYSPG = 092
(1316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1316)               Read Const[1] = 0000000000000000
(1316)               Write UREG = 00024892
(1316)               Write PageReprio[146] = 0
(1318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1318)               Read Const[103] = 0000000000000001
(1320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1320)               Read Const[103] = 0000000000000001
(1322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1322)               Read Const[26] = 0000000000000400
(1322)               Write alu.WR2 = 0000000000024c93
(1322)               Write cu.Cnt = 36c
(1322)               Write PHYSPG = 093
(1324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1324)               Read Const[1] = 0000000000000000
(1324)               Write UREG = 00024c93
(1324)               Write PageReprio[147] = 0
(1326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1326)               Read Const[103] = 0000000000000001
(1328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1328)               Read Const[103] = 0000000000000001
(1330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1330)               Read Const[26] = 0000000000000400
(1330)               Write alu.WR2 = 0000000000025094
(1330)               Write cu.Cnt = 36b
(1330)               Write PHYSPG = 094
(1332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1332)               Read Const[1] = 0000000000000000
(1332)               Write UREG = 00025094
(1332)               Write PageReprio[148] = 0
(1334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1334)               Read Const[103] = 0000000000000001
(1336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1336)               Read Const[103] = 0000000000000001
(1338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1338)               Read Const[26] = 0000000000000400
(1338)               Write alu.WR2 = 0000000000025495
(1338)               Write cu.Cnt = 36a
(1338)               Write PHYSPG = 095
(1340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1340)               Read Const[1] = 0000000000000000
(1340)               Write UREG = 00025495
(1340)               Write PageReprio[149] = 0
(1342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1342)               Read Const[103] = 0000000000000001
(1344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1344)               Read Const[103] = 0000000000000001
(1346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1346)               Read Const[26] = 0000000000000400
(1346)               Write alu.WR2 = 0000000000025896
(1346)               Write cu.Cnt = 369
(1346)               Write PHYSPG = 096
(1348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1348)               Read Const[1] = 0000000000000000
(1348)               Write UREG = 00025896
(1348)               Write PageReprio[150] = 0
(1350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1350)               Read Const[103] = 0000000000000001
(1352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1352)               Read Const[103] = 0000000000000001
(1354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1354)               Read Const[26] = 0000000000000400
(1354)               Write alu.WR2 = 0000000000025c97
(1354)               Write cu.Cnt = 368
(1354)               Write PHYSPG = 097
(1356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1356)               Read Const[1] = 0000000000000000
(1356)               Write UREG = 00025c97
(1356)               Write PageReprio[151] = 0
(1358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1358)               Read Const[103] = 0000000000000001
(1360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1360)               Read Const[103] = 0000000000000001
(1362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1362)               Read Const[26] = 0000000000000400
(1362)               Write alu.WR2 = 0000000000026098
(1362)               Write cu.Cnt = 367
(1362)               Write PHYSPG = 098
(1364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1364)               Read Const[1] = 0000000000000000
(1364)               Write UREG = 00026098
(1364)               Write PageReprio[152] = 0
(1366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1366)               Read Const[103] = 0000000000000001
(1368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1368)               Read Const[103] = 0000000000000001
(1370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1370)               Read Const[26] = 0000000000000400
(1370)               Write alu.WR2 = 0000000000026499
(1370)               Write cu.Cnt = 366
(1370)               Write PHYSPG = 099
(1372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1372)               Read Const[1] = 0000000000000000
(1372)               Write UREG = 00026499
(1372)               Write PageReprio[153] = 0
(1374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1374)               Read Const[103] = 0000000000000001
(1376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1376)               Read Const[103] = 0000000000000001
(1378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1378)               Read Const[26] = 0000000000000400
(1378)               Write alu.WR2 = 000000000002689a
(1378)               Write cu.Cnt = 365
(1378)               Write PHYSPG = 09a
(1380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1380)               Read Const[1] = 0000000000000000
(1380)               Write UREG = 0002689a
(1380)               Write PageReprio[154] = 0
(1382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1382)               Read Const[103] = 0000000000000001
(1384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1384)               Read Const[103] = 0000000000000001
(1386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1386)               Read Const[26] = 0000000000000400
(1386)               Write alu.WR2 = 0000000000026c9b
(1386)               Write cu.Cnt = 364
(1386)               Write PHYSPG = 09b
(1388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1388)               Read Const[1] = 0000000000000000
(1388)               Write UREG = 00026c9b
(1388)               Write PageReprio[155] = 0
(1390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1390)               Read Const[103] = 0000000000000001
(1392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1392)               Read Const[103] = 0000000000000001
(1394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1394)               Read Const[26] = 0000000000000400
(1394)               Write alu.WR2 = 000000000002709c
(1394)               Write cu.Cnt = 363
(1394)               Write PHYSPG = 09c
(1396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1396)               Read Const[1] = 0000000000000000
(1396)               Write UREG = 0002709c
(1396)               Write PageReprio[156] = 0
(1398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1398)               Read Const[103] = 0000000000000001
(1400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1400)               Read Const[103] = 0000000000000001
(1402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1402)               Read Const[26] = 0000000000000400
(1402)               Write alu.WR2 = 000000000002749d
(1402)               Write cu.Cnt = 362
(1402)               Write PHYSPG = 09d
(1404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1404)               Read Const[1] = 0000000000000000
(1404)               Write UREG = 0002749d
(1404)               Write PageReprio[157] = 0
(1406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1406)               Read Const[103] = 0000000000000001
(1408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1408)               Read Const[103] = 0000000000000001
(1410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1410)               Read Const[26] = 0000000000000400
(1410)               Write alu.WR2 = 000000000002789e
(1410)               Write cu.Cnt = 361
(1410)               Write PHYSPG = 09e
(1412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1412)               Read Const[1] = 0000000000000000
(1412)               Write UREG = 0002789e
(1412)               Write PageReprio[158] = 0
(1414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1414)               Read Const[103] = 0000000000000001
(1416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1416)               Read Const[103] = 0000000000000001
(1418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1418)               Read Const[26] = 0000000000000400
(1418)               Write alu.WR2 = 0000000000027c9f
(1418)               Write cu.Cnt = 360
(1418)               Write PHYSPG = 09f
(1420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1420)               Read Const[1] = 0000000000000000
(1420)               Write UREG = 00027c9f
(1420)               Write PageReprio[159] = 0
(1422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1422)               Read Const[103] = 0000000000000001
(1424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1424)               Read Const[103] = 0000000000000001
(1426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1426)               Read Const[26] = 0000000000000400
(1426)               Write alu.WR2 = 00000000000280a0
(1426)               Write cu.Cnt = 35f
(1426)               Write PHYSPG = 0a0
(1428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1428)               Read Const[1] = 0000000000000000
(1428)               Write UREG = 000280a0
(1428)               Write PageReprio[160] = 0
(1430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1430)               Read Const[103] = 0000000000000001
(1432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1432)               Read Const[103] = 0000000000000001
(1434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1434)               Read Const[26] = 0000000000000400
(1434)               Write alu.WR2 = 00000000000284a1
(1434)               Write cu.Cnt = 35e
(1434)               Write PHYSPG = 0a1
(1436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1436)               Read Const[1] = 0000000000000000
(1436)               Write UREG = 000284a1
(1436)               Write PageReprio[161] = 0
(1438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1438)               Read Const[103] = 0000000000000001
(1440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1440)               Read Const[103] = 0000000000000001
(1442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1442)               Read Const[26] = 0000000000000400
(1442)               Write alu.WR2 = 00000000000288a2
(1442)               Write cu.Cnt = 35d
(1442)               Write PHYSPG = 0a2
(1444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1444)               Read Const[1] = 0000000000000000
(1444)               Write UREG = 000288a2
(1444)               Write PageReprio[162] = 0
(1446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1446)               Read Const[103] = 0000000000000001
(1448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1448)               Read Const[103] = 0000000000000001
(1450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1450)               Read Const[26] = 0000000000000400
(1450)               Write alu.WR2 = 0000000000028ca3
(1450)               Write cu.Cnt = 35c
(1450)               Write PHYSPG = 0a3
(1452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1452)               Read Const[1] = 0000000000000000
(1452)               Write UREG = 00028ca3
(1452)               Write PageReprio[163] = 0
(1454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1454)               Read Const[103] = 0000000000000001
(1456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1456)               Read Const[103] = 0000000000000001
(1458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1458)               Read Const[26] = 0000000000000400
(1458)               Write alu.WR2 = 00000000000290a4
(1458)               Write cu.Cnt = 35b
(1458)               Write PHYSPG = 0a4
(1460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1460)               Read Const[1] = 0000000000000000
(1460)               Write UREG = 000290a4
(1460)               Write PageReprio[164] = 0
(1462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1462)               Read Const[103] = 0000000000000001
(1464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1464)               Read Const[103] = 0000000000000001
(1466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1466)               Read Const[26] = 0000000000000400
(1466)               Write alu.WR2 = 00000000000294a5
(1466)               Write cu.Cnt = 35a
(1466)               Write PHYSPG = 0a5
(1468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1468)               Read Const[1] = 0000000000000000
(1468)               Write UREG = 000294a5
(1468)               Write PageReprio[165] = 0
(1470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1470)               Read Const[103] = 0000000000000001
(1472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1472)               Read Const[103] = 0000000000000001
(1474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1474)               Read Const[26] = 0000000000000400
(1474)               Write alu.WR2 = 00000000000298a6
(1474)               Write cu.Cnt = 359
(1474)               Write PHYSPG = 0a6
(1476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1476)               Read Const[1] = 0000000000000000
(1476)               Write UREG = 000298a6
(1476)               Write PageReprio[166] = 0
(1478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1478)               Read Const[103] = 0000000000000001
(1480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1480)               Read Const[103] = 0000000000000001
(1482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1482)               Read Const[26] = 0000000000000400
(1482)               Write alu.WR2 = 0000000000029ca7
(1482)               Write cu.Cnt = 358
(1482)               Write PHYSPG = 0a7
(1484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1484)               Read Const[1] = 0000000000000000
(1484)               Write UREG = 00029ca7
(1484)               Write PageReprio[167] = 0
(1486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1486)               Read Const[103] = 0000000000000001
(1488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1488)               Read Const[103] = 0000000000000001
(1490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1490)               Read Const[26] = 0000000000000400
(1490)               Write alu.WR2 = 000000000002a0a8
(1490)               Write cu.Cnt = 357
(1490)               Write PHYSPG = 0a8
(1492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1492)               Read Const[1] = 0000000000000000
(1492)               Write UREG = 0002a0a8
(1492)               Write PageReprio[168] = 0
(1494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1494)               Read Const[103] = 0000000000000001
(1496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1496)               Read Const[103] = 0000000000000001
(1498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1498)               Read Const[26] = 0000000000000400
(1498)               Write alu.WR2 = 000000000002a4a9
(1498)               Write cu.Cnt = 356
(1498)               Write PHYSPG = 0a9
(1500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1500)               Read Const[1] = 0000000000000000
(1500)               Write UREG = 0002a4a9
(1500)               Write PageReprio[169] = 0
(1502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1502)               Read Const[103] = 0000000000000001
(1504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1504)               Read Const[103] = 0000000000000001
(1506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1506)               Read Const[26] = 0000000000000400
(1506)               Write alu.WR2 = 000000000002a8aa
(1506)               Write cu.Cnt = 355
(1506)               Write PHYSPG = 0aa
(1508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1508)               Read Const[1] = 0000000000000000
(1508)               Write UREG = 0002a8aa
(1508)               Write PageReprio[170] = 0
(1510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1510)               Read Const[103] = 0000000000000001
(1512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1512)               Read Const[103] = 0000000000000001
(1514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1514)               Read Const[26] = 0000000000000400
(1514)               Write alu.WR2 = 000000000002acab
(1514)               Write cu.Cnt = 354
(1514)               Write PHYSPG = 0ab
(1516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1516)               Read Const[1] = 0000000000000000
(1516)               Write UREG = 0002acab
(1516)               Write PageReprio[171] = 0
(1518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1518)               Read Const[103] = 0000000000000001
(1520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1520)               Read Const[103] = 0000000000000001
(1522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1522)               Read Const[26] = 0000000000000400
(1522)               Write alu.WR2 = 000000000002b0ac
(1522)               Write cu.Cnt = 353
(1522)               Write PHYSPG = 0ac
(1524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1524)               Read Const[1] = 0000000000000000
(1524)               Write UREG = 0002b0ac
(1524)               Write PageReprio[172] = 0
(1526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1526)               Read Const[103] = 0000000000000001
(1528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1528)               Read Const[103] = 0000000000000001
(1530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1530)               Read Const[26] = 0000000000000400
(1530)               Write alu.WR2 = 000000000002b4ad
(1530)               Write cu.Cnt = 352
(1530)               Write PHYSPG = 0ad
(1532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1532)               Read Const[1] = 0000000000000000
(1532)               Write UREG = 0002b4ad
(1532)               Write PageReprio[173] = 0
(1534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1534)               Read Const[103] = 0000000000000001
(1536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1536)               Read Const[103] = 0000000000000001
(1538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1538)               Read Const[26] = 0000000000000400
(1538)               Write alu.WR2 = 000000000002b8ae
(1538)               Write cu.Cnt = 351
(1538)               Write PHYSPG = 0ae
(1540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1540)               Read Const[1] = 0000000000000000
(1540)               Write UREG = 0002b8ae
(1540)               Write PageReprio[174] = 0
(1542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1542)               Read Const[103] = 0000000000000001
(1544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1544)               Read Const[103] = 0000000000000001
(1546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1546)               Read Const[26] = 0000000000000400
(1546)               Write alu.WR2 = 000000000002bcaf
(1546)               Write cu.Cnt = 350
(1546)               Write PHYSPG = 0af
(1548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1548)               Read Const[1] = 0000000000000000
(1548)               Write UREG = 0002bcaf
(1548)               Write PageReprio[175] = 0
(1550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1550)               Read Const[103] = 0000000000000001
(1552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1552)               Read Const[103] = 0000000000000001
(1554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1554)               Read Const[26] = 0000000000000400
(1554)               Write alu.WR2 = 000000000002c0b0
(1554)               Write cu.Cnt = 34f
(1554)               Write PHYSPG = 0b0
(1556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1556)               Read Const[1] = 0000000000000000
(1556)               Write UREG = 0002c0b0
(1556)               Write PageReprio[176] = 0
(1558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1558)               Read Const[103] = 0000000000000001
(1560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1560)               Read Const[103] = 0000000000000001
(1562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1562)               Read Const[26] = 0000000000000400
(1562)               Write alu.WR2 = 000000000002c4b1
(1562)               Write cu.Cnt = 34e
(1562)               Write PHYSPG = 0b1
(1564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1564)               Read Const[1] = 0000000000000000
(1564)               Write UREG = 0002c4b1
(1564)               Write PageReprio[177] = 0
(1566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1566)               Read Const[103] = 0000000000000001
(1568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1568)               Read Const[103] = 0000000000000001
(1570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1570)               Read Const[26] = 0000000000000400
(1570)               Write alu.WR2 = 000000000002c8b2
(1570)               Write cu.Cnt = 34d
(1570)               Write PHYSPG = 0b2
(1572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1572)               Read Const[1] = 0000000000000000
(1572)               Write UREG = 0002c8b2
(1572)               Write PageReprio[178] = 0
(1574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1574)               Read Const[103] = 0000000000000001
(1576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1576)               Read Const[103] = 0000000000000001
(1578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1578)               Read Const[26] = 0000000000000400
(1578)               Write alu.WR2 = 000000000002ccb3
(1578)               Write cu.Cnt = 34c
(1578)               Write PHYSPG = 0b3
(1580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1580)               Read Const[1] = 0000000000000000
(1580)               Write UREG = 0002ccb3
(1580)               Write PageReprio[179] = 0
(1582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1582)               Read Const[103] = 0000000000000001
(1584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1584)               Read Const[103] = 0000000000000001
(1586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1586)               Read Const[26] = 0000000000000400
(1586)               Write alu.WR2 = 000000000002d0b4
(1586)               Write cu.Cnt = 34b
(1586)               Write PHYSPG = 0b4
(1588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1588)               Read Const[1] = 0000000000000000
(1588)               Write UREG = 0002d0b4
(1588)               Write PageReprio[180] = 0
(1590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1590)               Read Const[103] = 0000000000000001
(1592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1592)               Read Const[103] = 0000000000000001
(1594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1594)               Read Const[26] = 0000000000000400
(1594)               Write alu.WR2 = 000000000002d4b5
(1594)               Write cu.Cnt = 34a
(1594)               Write PHYSPG = 0b5
(1596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1596)               Read Const[1] = 0000000000000000
(1596)               Write UREG = 0002d4b5
(1596)               Write PageReprio[181] = 0
(1598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1598)               Read Const[103] = 0000000000000001
(1600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1600)               Read Const[103] = 0000000000000001
(1602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1602)               Read Const[26] = 0000000000000400
(1602)               Write alu.WR2 = 000000000002d8b6
(1602)               Write cu.Cnt = 349
(1602)               Write PHYSPG = 0b6
(1604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1604)               Read Const[1] = 0000000000000000
(1604)               Write UREG = 0002d8b6
(1604)               Write PageReprio[182] = 0
(1606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1606)               Read Const[103] = 0000000000000001
(1608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1608)               Read Const[103] = 0000000000000001
(1610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1610)               Read Const[26] = 0000000000000400
(1610)               Write alu.WR2 = 000000000002dcb7
(1610)               Write cu.Cnt = 348
(1610)               Write PHYSPG = 0b7
(1612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1612)               Read Const[1] = 0000000000000000
(1612)               Write UREG = 0002dcb7
(1612)               Write PageReprio[183] = 0
(1614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1614)               Read Const[103] = 0000000000000001
(1616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1616)               Read Const[103] = 0000000000000001
(1618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1618)               Read Const[26] = 0000000000000400
(1618)               Write alu.WR2 = 000000000002e0b8
(1618)               Write cu.Cnt = 347
(1618)               Write PHYSPG = 0b8
(1620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1620)               Read Const[1] = 0000000000000000
(1620)               Write UREG = 0002e0b8
(1620)               Write PageReprio[184] = 0
(1622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1622)               Read Const[103] = 0000000000000001
(1624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1624)               Read Const[103] = 0000000000000001
(1626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1626)               Read Const[26] = 0000000000000400
(1626)               Write alu.WR2 = 000000000002e4b9
(1626)               Write cu.Cnt = 346
(1626)               Write PHYSPG = 0b9
(1628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1628)               Read Const[1] = 0000000000000000
(1628)               Write UREG = 0002e4b9
(1628)               Write PageReprio[185] = 0
(1630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1630)               Read Const[103] = 0000000000000001
(1632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1632)               Read Const[103] = 0000000000000001
(1634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1634)               Read Const[26] = 0000000000000400
(1634)               Write alu.WR2 = 000000000002e8ba
(1634)               Write cu.Cnt = 345
(1634)               Write PHYSPG = 0ba
(1636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1636)               Read Const[1] = 0000000000000000
(1636)               Write UREG = 0002e8ba
(1636)               Write PageReprio[186] = 0
(1638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1638)               Read Const[103] = 0000000000000001
(1640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1640)               Read Const[103] = 0000000000000001
(1642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1642)               Read Const[26] = 0000000000000400
(1642)               Write alu.WR2 = 000000000002ecbb
(1642)               Write cu.Cnt = 344
(1642)               Write PHYSPG = 0bb
(1644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1644)               Read Const[1] = 0000000000000000
(1644)               Write UREG = 0002ecbb
(1644)               Write PageReprio[187] = 0
(1646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1646)               Read Const[103] = 0000000000000001
(1648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1648)               Read Const[103] = 0000000000000001
(1650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1650)               Read Const[26] = 0000000000000400
(1650)               Write alu.WR2 = 000000000002f0bc
(1650)               Write cu.Cnt = 343
(1650)               Write PHYSPG = 0bc
(1652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1652)               Read Const[1] = 0000000000000000
(1652)               Write UREG = 0002f0bc
(1652)               Write PageReprio[188] = 0
(1654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1654)               Read Const[103] = 0000000000000001
(1656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1656)               Read Const[103] = 0000000000000001
(1658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1658)               Read Const[26] = 0000000000000400
(1658)               Write alu.WR2 = 000000000002f4bd
(1658)               Write cu.Cnt = 342
(1658)               Write PHYSPG = 0bd
(1660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1660)               Read Const[1] = 0000000000000000
(1660)               Write UREG = 0002f4bd
(1660)               Write PageReprio[189] = 0
(1662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1662)               Read Const[103] = 0000000000000001
(1664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1664)               Read Const[103] = 0000000000000001
(1666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1666)               Read Const[26] = 0000000000000400
(1666)               Write alu.WR2 = 000000000002f8be
(1666)               Write cu.Cnt = 341
(1666)               Write PHYSPG = 0be
(1668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1668)               Read Const[1] = 0000000000000000
(1668)               Write UREG = 0002f8be
(1668)               Write PageReprio[190] = 0
(1670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1670)               Read Const[103] = 0000000000000001
(1672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1672)               Read Const[103] = 0000000000000001
(1674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1674)               Read Const[26] = 0000000000000400
(1674)               Write alu.WR2 = 000000000002fcbf
(1674)               Write cu.Cnt = 340
(1674)               Write PHYSPG = 0bf
(1676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1676)               Read Const[1] = 0000000000000000
(1676)               Write UREG = 0002fcbf
(1676)               Write PageReprio[191] = 0
(1678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1678)               Read Const[103] = 0000000000000001
(1680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1680)               Read Const[103] = 0000000000000001
(1682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1682)               Read Const[26] = 0000000000000400
(1682)               Write alu.WR2 = 00000000000300c0
(1682)               Write cu.Cnt = 33f
(1682)               Write PHYSPG = 0c0
(1684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1684)               Read Const[1] = 0000000000000000
(1684)               Write UREG = 000300c0
(1684)               Write PageReprio[192] = 0
(1686) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1686)               Read Const[103] = 0000000000000001
(1688) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1688)               Read Const[103] = 0000000000000001
(1690) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1690)               Read Const[26] = 0000000000000400
(1690)               Write alu.WR2 = 00000000000304c1
(1690)               Write cu.Cnt = 33e
(1690)               Write PHYSPG = 0c1
(1692) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1692)               Read Const[1] = 0000000000000000
(1692)               Write UREG = 000304c1
(1692)               Write PageReprio[193] = 0
(1694) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1694)               Read Const[103] = 0000000000000001
(1696) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1696)               Read Const[103] = 0000000000000001
(1698) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1698)               Read Const[26] = 0000000000000400
(1698)               Write alu.WR2 = 00000000000308c2
(1698)               Write cu.Cnt = 33d
(1698)               Write PHYSPG = 0c2
(1700) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1700)               Read Const[1] = 0000000000000000
(1700)               Write UREG = 000308c2
(1700)               Write PageReprio[194] = 0
(1702) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1702)               Read Const[103] = 0000000000000001
(1704) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1704)               Read Const[103] = 0000000000000001
(1706) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1706)               Read Const[26] = 0000000000000400
(1706)               Write alu.WR2 = 0000000000030cc3
(1706)               Write cu.Cnt = 33c
(1706)               Write PHYSPG = 0c3
(1708) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1708)               Read Const[1] = 0000000000000000
(1708)               Write UREG = 00030cc3
(1708)               Write PageReprio[195] = 0
(1710) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1710)               Read Const[103] = 0000000000000001
(1712) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1712)               Read Const[103] = 0000000000000001
(1714) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1714)               Read Const[26] = 0000000000000400
(1714)               Write alu.WR2 = 00000000000310c4
(1714)               Write cu.Cnt = 33b
(1714)               Write PHYSPG = 0c4
(1716) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1716)               Read Const[1] = 0000000000000000
(1716)               Write UREG = 000310c4
(1716)               Write PageReprio[196] = 0
(1718) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1718)               Read Const[103] = 0000000000000001
(1720) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1720)               Read Const[103] = 0000000000000001
(1722) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1722)               Read Const[26] = 0000000000000400
(1722)               Write alu.WR2 = 00000000000314c5
(1722)               Write cu.Cnt = 33a
(1722)               Write PHYSPG = 0c5
(1724) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1724)               Read Const[1] = 0000000000000000
(1724)               Write UREG = 000314c5
(1724)               Write PageReprio[197] = 0
(1726) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1726)               Read Const[103] = 0000000000000001
(1728) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1728)               Read Const[103] = 0000000000000001
(1730) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1730)               Read Const[26] = 0000000000000400
(1730)               Write alu.WR2 = 00000000000318c6
(1730)               Write cu.Cnt = 339
(1730)               Write PHYSPG = 0c6
(1732) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1732)               Read Const[1] = 0000000000000000
(1732)               Write UREG = 000318c6
(1732)               Write PageReprio[198] = 0
(1734) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1734)               Read Const[103] = 0000000000000001
(1736) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1736)               Read Const[103] = 0000000000000001
(1738) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1738)               Read Const[26] = 0000000000000400
(1738)               Write alu.WR2 = 0000000000031cc7
(1738)               Write cu.Cnt = 338
(1738)               Write PHYSPG = 0c7
(1740) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1740)               Read Const[1] = 0000000000000000
(1740)               Write UREG = 00031cc7
(1740)               Write PageReprio[199] = 0
(1742) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1742)               Read Const[103] = 0000000000000001
(1744) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1744)               Read Const[103] = 0000000000000001
(1746) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1746)               Read Const[26] = 0000000000000400
(1746)               Write alu.WR2 = 00000000000320c8
(1746)               Write cu.Cnt = 337
(1746)               Write PHYSPG = 0c8
(1748) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1748)               Read Const[1] = 0000000000000000
(1748)               Write UREG = 000320c8
(1748)               Write PageReprio[200] = 0
(1750) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1750)               Read Const[103] = 0000000000000001
(1752) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1752)               Read Const[103] = 0000000000000001
(1754) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1754)               Read Const[26] = 0000000000000400
(1754)               Write alu.WR2 = 00000000000324c9
(1754)               Write cu.Cnt = 336
(1754)               Write PHYSPG = 0c9
(1756) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1756)               Read Const[1] = 0000000000000000
(1756)               Write UREG = 000324c9
(1756)               Write PageReprio[201] = 0
(1758) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1758)               Read Const[103] = 0000000000000001
(1760) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1760)               Read Const[103] = 0000000000000001
(1762) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1762)               Read Const[26] = 0000000000000400
(1762)               Write alu.WR2 = 00000000000328ca
(1762)               Write cu.Cnt = 335
(1762)               Write PHYSPG = 0ca
(1764) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1764)               Read Const[1] = 0000000000000000
(1764)               Write UREG = 000328ca
(1764)               Write PageReprio[202] = 0
(1766) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1766)               Read Const[103] = 0000000000000001
(1768) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1768)               Read Const[103] = 0000000000000001
(1770) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1770)               Read Const[26] = 0000000000000400
(1770)               Write alu.WR2 = 0000000000032ccb
(1770)               Write cu.Cnt = 334
(1770)               Write PHYSPG = 0cb
(1772) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1772)               Read Const[1] = 0000000000000000
(1772)               Write UREG = 00032ccb
(1772)               Write PageReprio[203] = 0
(1774) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1774)               Read Const[103] = 0000000000000001
(1776) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1776)               Read Const[103] = 0000000000000001
(1778) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1778)               Read Const[26] = 0000000000000400
(1778)               Write alu.WR2 = 00000000000330cc
(1778)               Write cu.Cnt = 333
(1778)               Write PHYSPG = 0cc
(1780) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1780)               Read Const[1] = 0000000000000000
(1780)               Write UREG = 000330cc
(1780)               Write PageReprio[204] = 0
(1782) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1782)               Read Const[103] = 0000000000000001
(1784) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1784)               Read Const[103] = 0000000000000001
(1786) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1786)               Read Const[26] = 0000000000000400
(1786)               Write alu.WR2 = 00000000000334cd
(1786)               Write cu.Cnt = 332
(1786)               Write PHYSPG = 0cd
(1788) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1788)               Read Const[1] = 0000000000000000
(1788)               Write UREG = 000334cd
(1788)               Write PageReprio[205] = 0
(1790) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1790)               Read Const[103] = 0000000000000001
(1792) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1792)               Read Const[103] = 0000000000000001
(1794) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1794)               Read Const[26] = 0000000000000400
(1794)               Write alu.WR2 = 00000000000338ce
(1794)               Write cu.Cnt = 331
(1794)               Write PHYSPG = 0ce
(1796) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1796)               Read Const[1] = 0000000000000000
(1796)               Write UREG = 000338ce
(1796)               Write PageReprio[206] = 0
(1798) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1798)               Read Const[103] = 0000000000000001
(1800) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1800)               Read Const[103] = 0000000000000001
(1802) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1802)               Read Const[26] = 0000000000000400
(1802)               Write alu.WR2 = 0000000000033ccf
(1802)               Write cu.Cnt = 330
(1802)               Write PHYSPG = 0cf
(1804) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1804)               Read Const[1] = 0000000000000000
(1804)               Write UREG = 00033ccf
(1804)               Write PageReprio[207] = 0
(1806) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1806)               Read Const[103] = 0000000000000001
(1808) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1808)               Read Const[103] = 0000000000000001
(1810) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1810)               Read Const[26] = 0000000000000400
(1810)               Write alu.WR2 = 00000000000340d0
(1810)               Write cu.Cnt = 32f
(1810)               Write PHYSPG = 0d0
(1812) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1812)               Read Const[1] = 0000000000000000
(1812)               Write UREG = 000340d0
(1812)               Write PageReprio[208] = 0
(1814) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1814)               Read Const[103] = 0000000000000001
(1816) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1816)               Read Const[103] = 0000000000000001
(1818) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1818)               Read Const[26] = 0000000000000400
(1818)               Write alu.WR2 = 00000000000344d1
(1818)               Write cu.Cnt = 32e
(1818)               Write PHYSPG = 0d1
(1820) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1820)               Read Const[1] = 0000000000000000
(1820)               Write UREG = 000344d1
(1820)               Write PageReprio[209] = 0
(1822) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1822)               Read Const[103] = 0000000000000001
(1824) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1824)               Read Const[103] = 0000000000000001
(1826) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1826)               Read Const[26] = 0000000000000400
(1826)               Write alu.WR2 = 00000000000348d2
(1826)               Write cu.Cnt = 32d
(1826)               Write PHYSPG = 0d2
(1828) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1828)               Read Const[1] = 0000000000000000
(1828)               Write UREG = 000348d2
(1828)               Write PageReprio[210] = 0
(1830) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1830)               Read Const[103] = 0000000000000001
(1832) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1832)               Read Const[103] = 0000000000000001
(1834) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1834)               Read Const[26] = 0000000000000400
(1834)               Write alu.WR2 = 0000000000034cd3
(1834)               Write cu.Cnt = 32c
(1834)               Write PHYSPG = 0d3
(1836) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1836)               Read Const[1] = 0000000000000000
(1836)               Write UREG = 00034cd3
(1836)               Write PageReprio[211] = 0
(1838) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1838)               Read Const[103] = 0000000000000001
(1840) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1840)               Read Const[103] = 0000000000000001
(1842) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1842)               Read Const[26] = 0000000000000400
(1842)               Write alu.WR2 = 00000000000350d4
(1842)               Write cu.Cnt = 32b
(1842)               Write PHYSPG = 0d4
(1844) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1844)               Read Const[1] = 0000000000000000
(1844)               Write UREG = 000350d4
(1844)               Write PageReprio[212] = 0
(1846) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1846)               Read Const[103] = 0000000000000001
(1848) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1848)               Read Const[103] = 0000000000000001
(1850) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1850)               Read Const[26] = 0000000000000400
(1850)               Write alu.WR2 = 00000000000354d5
(1850)               Write cu.Cnt = 32a
(1850)               Write PHYSPG = 0d5
(1852) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1852)               Read Const[1] = 0000000000000000
(1852)               Write UREG = 000354d5
(1852)               Write PageReprio[213] = 0
(1854) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1854)               Read Const[103] = 0000000000000001
(1856) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1856)               Read Const[103] = 0000000000000001
(1858) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1858)               Read Const[26] = 0000000000000400
(1858)               Write alu.WR2 = 00000000000358d6
(1858)               Write cu.Cnt = 329
(1858)               Write PHYSPG = 0d6
(1860) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1860)               Read Const[1] = 0000000000000000
(1860)               Write UREG = 000358d6
(1860)               Write PageReprio[214] = 0
(1862) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1862)               Read Const[103] = 0000000000000001
(1864) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1864)               Read Const[103] = 0000000000000001
(1866) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1866)               Read Const[26] = 0000000000000400
(1866)               Write alu.WR2 = 0000000000035cd7
(1866)               Write cu.Cnt = 328
(1866)               Write PHYSPG = 0d7
(1868) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1868)               Read Const[1] = 0000000000000000
(1868)               Write UREG = 00035cd7
(1868)               Write PageReprio[215] = 0
(1870) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1870)               Read Const[103] = 0000000000000001
(1872) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1872)               Read Const[103] = 0000000000000001
(1874) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1874)               Read Const[26] = 0000000000000400
(1874)               Write alu.WR2 = 00000000000360d8
(1874)               Write cu.Cnt = 327
(1874)               Write PHYSPG = 0d8
(1876) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1876)               Read Const[1] = 0000000000000000
(1876)               Write UREG = 000360d8
(1876)               Write PageReprio[216] = 0
(1878) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1878)               Read Const[103] = 0000000000000001
(1880) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1880)               Read Const[103] = 0000000000000001
(1882) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1882)               Read Const[26] = 0000000000000400
(1882)               Write alu.WR2 = 00000000000364d9
(1882)               Write cu.Cnt = 326
(1882)               Write PHYSPG = 0d9
(1884) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1884)               Read Const[1] = 0000000000000000
(1884)               Write UREG = 000364d9
(1884)               Write PageReprio[217] = 0
(1886) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1886)               Read Const[103] = 0000000000000001
(1888) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1888)               Read Const[103] = 0000000000000001
(1890) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1890)               Read Const[26] = 0000000000000400
(1890)               Write alu.WR2 = 00000000000368da
(1890)               Write cu.Cnt = 325
(1890)               Write PHYSPG = 0da
(1892) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1892)               Read Const[1] = 0000000000000000
(1892)               Write UREG = 000368da
(1892)               Write PageReprio[218] = 0
(1894) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1894)               Read Const[103] = 0000000000000001
(1896) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1896)               Read Const[103] = 0000000000000001
(1898) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1898)               Read Const[26] = 0000000000000400
(1898)               Write alu.WR2 = 0000000000036cdb
(1898)               Write cu.Cnt = 324
(1898)               Write PHYSPG = 0db
(1900) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1900)               Read Const[1] = 0000000000000000
(1900)               Write UREG = 00036cdb
(1900)               Write PageReprio[219] = 0
(1902) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1902)               Read Const[103] = 0000000000000001
(1904) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1904)               Read Const[103] = 0000000000000001
(1906) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1906)               Read Const[26] = 0000000000000400
(1906)               Write alu.WR2 = 00000000000370dc
(1906)               Write cu.Cnt = 323
(1906)               Write PHYSPG = 0dc
(1908) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1908)               Read Const[1] = 0000000000000000
(1908)               Write UREG = 000370dc
(1908)               Write PageReprio[220] = 0
(1910) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1910)               Read Const[103] = 0000000000000001
(1912) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1912)               Read Const[103] = 0000000000000001
(1914) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1914)               Read Const[26] = 0000000000000400
(1914)               Write alu.WR2 = 00000000000374dd
(1914)               Write cu.Cnt = 322
(1914)               Write PHYSPG = 0dd
(1916) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1916)               Read Const[1] = 0000000000000000
(1916)               Write UREG = 000374dd
(1916)               Write PageReprio[221] = 0
(1918) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1918)               Read Const[103] = 0000000000000001
(1920) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1920)               Read Const[103] = 0000000000000001
(1922) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1922)               Read Const[26] = 0000000000000400
(1922)               Write alu.WR2 = 00000000000378de
(1922)               Write cu.Cnt = 321
(1922)               Write PHYSPG = 0de
(1924) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1924)               Read Const[1] = 0000000000000000
(1924)               Write UREG = 000378de
(1924)               Write PageReprio[222] = 0
(1926) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1926)               Read Const[103] = 0000000000000001
(1928) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1928)               Read Const[103] = 0000000000000001
(1930) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1930)               Read Const[26] = 0000000000000400
(1930)               Write alu.WR2 = 0000000000037cdf
(1930)               Write cu.Cnt = 320
(1930)               Write PHYSPG = 0df
(1932) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1932)               Read Const[1] = 0000000000000000
(1932)               Write UREG = 00037cdf
(1932)               Write PageReprio[223] = 0
(1934) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1934)               Read Const[103] = 0000000000000001
(1936) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1936)               Read Const[103] = 0000000000000001
(1938) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1938)               Read Const[26] = 0000000000000400
(1938)               Write alu.WR2 = 00000000000380e0
(1938)               Write cu.Cnt = 31f
(1938)               Write PHYSPG = 0e0
(1940) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1940)               Read Const[1] = 0000000000000000
(1940)               Write UREG = 000380e0
(1940)               Write PageReprio[224] = 0
(1942) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1942)               Read Const[103] = 0000000000000001
(1944) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1944)               Read Const[103] = 0000000000000001
(1946) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1946)               Read Const[26] = 0000000000000400
(1946)               Write alu.WR2 = 00000000000384e1
(1946)               Write cu.Cnt = 31e
(1946)               Write PHYSPG = 0e1
(1948) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1948)               Read Const[1] = 0000000000000000
(1948)               Write UREG = 000384e1
(1948)               Write PageReprio[225] = 0
(1950) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1950)               Read Const[103] = 0000000000000001
(1952) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1952)               Read Const[103] = 0000000000000001
(1954) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1954)               Read Const[26] = 0000000000000400
(1954)               Write alu.WR2 = 00000000000388e2
(1954)               Write cu.Cnt = 31d
(1954)               Write PHYSPG = 0e2
(1956) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1956)               Read Const[1] = 0000000000000000
(1956)               Write UREG = 000388e2
(1956)               Write PageReprio[226] = 0
(1958) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1958)               Read Const[103] = 0000000000000001
(1960) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1960)               Read Const[103] = 0000000000000001
(1962) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1962)               Read Const[26] = 0000000000000400
(1962)               Write alu.WR2 = 0000000000038ce3
(1962)               Write cu.Cnt = 31c
(1962)               Write PHYSPG = 0e3
(1964) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1964)               Read Const[1] = 0000000000000000
(1964)               Write UREG = 00038ce3
(1964)               Write PageReprio[227] = 0
(1966) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1966)               Read Const[103] = 0000000000000001
(1968) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1968)               Read Const[103] = 0000000000000001
(1970) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1970)               Read Const[26] = 0000000000000400
(1970)               Write alu.WR2 = 00000000000390e4
(1970)               Write cu.Cnt = 31b
(1970)               Write PHYSPG = 0e4
(1972) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1972)               Read Const[1] = 0000000000000000
(1972)               Write UREG = 000390e4
(1972)               Write PageReprio[228] = 0
(1974) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1974)               Read Const[103] = 0000000000000001
(1976) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1976)               Read Const[103] = 0000000000000001
(1978) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1978)               Read Const[26] = 0000000000000400
(1978)               Write alu.WR2 = 00000000000394e5
(1978)               Write cu.Cnt = 31a
(1978)               Write PHYSPG = 0e5
(1980) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1980)               Read Const[1] = 0000000000000000
(1980)               Write UREG = 000394e5
(1980)               Write PageReprio[229] = 0
(1982) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1982)               Read Const[103] = 0000000000000001
(1984) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1984)               Read Const[103] = 0000000000000001
(1986) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1986)               Read Const[26] = 0000000000000400
(1986)               Write alu.WR2 = 00000000000398e6
(1986)               Write cu.Cnt = 319
(1986)               Write PHYSPG = 0e6
(1988) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1988)               Read Const[1] = 0000000000000000
(1988)               Write UREG = 000398e6
(1988)               Write PageReprio[230] = 0
(1990) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1990)               Read Const[103] = 0000000000000001
(1992) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(1992)               Read Const[103] = 0000000000000001
(1994) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(1994)               Read Const[26] = 0000000000000400
(1994)               Write alu.WR2 = 0000000000039ce7
(1994)               Write cu.Cnt = 318
(1994)               Write PHYSPG = 0e7
(1996) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(1996)               Read Const[1] = 0000000000000000
(1996)               Write UREG = 00039ce7
(1996)               Write PageReprio[231] = 0
(1998) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(1998)               Read Const[103] = 0000000000000001
(2000) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2000)               Read Const[103] = 0000000000000001
(2002) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2002)               Read Const[26] = 0000000000000400
(2002)               Write alu.WR2 = 000000000003a0e8
(2002)               Write cu.Cnt = 317
(2002)               Write PHYSPG = 0e8
(2004) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2004)               Read Const[1] = 0000000000000000
(2004)               Write UREG = 0003a0e8
(2004)               Write PageReprio[232] = 0
(2006) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2006)               Read Const[103] = 0000000000000001
(2008) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2008)               Read Const[103] = 0000000000000001
(2010) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2010)               Read Const[26] = 0000000000000400
(2010)               Write alu.WR2 = 000000000003a4e9
(2010)               Write cu.Cnt = 316
(2010)               Write PHYSPG = 0e9
(2012) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2012)               Read Const[1] = 0000000000000000
(2012)               Write UREG = 0003a4e9
(2012)               Write PageReprio[233] = 0
(2014) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2014)               Read Const[103] = 0000000000000001
(2016) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2016)               Read Const[103] = 0000000000000001
(2018) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2018)               Read Const[26] = 0000000000000400
(2018)               Write alu.WR2 = 000000000003a8ea
(2018)               Write cu.Cnt = 315
(2018)               Write PHYSPG = 0ea
(2020) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2020)               Read Const[1] = 0000000000000000
(2020)               Write UREG = 0003a8ea
(2020)               Write PageReprio[234] = 0
(2022) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2022)               Read Const[103] = 0000000000000001
(2024) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2024)               Read Const[103] = 0000000000000001
(2026) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2026)               Read Const[26] = 0000000000000400
(2026)               Write alu.WR2 = 000000000003aceb
(2026)               Write cu.Cnt = 314
(2026)               Write PHYSPG = 0eb
(2028) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2028)               Read Const[1] = 0000000000000000
(2028)               Write UREG = 0003aceb
(2028)               Write PageReprio[235] = 0
(2030) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2030)               Read Const[103] = 0000000000000001
(2032) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2032)               Read Const[103] = 0000000000000001
(2034) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2034)               Read Const[26] = 0000000000000400
(2034)               Write alu.WR2 = 000000000003b0ec
(2034)               Write cu.Cnt = 313
(2034)               Write PHYSPG = 0ec
(2036) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2036)               Read Const[1] = 0000000000000000
(2036)               Write UREG = 0003b0ec
(2036)               Write PageReprio[236] = 0
(2038) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2038)               Read Const[103] = 0000000000000001
(2040) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2040)               Read Const[103] = 0000000000000001
(2042) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2042)               Read Const[26] = 0000000000000400
(2042)               Write alu.WR2 = 000000000003b4ed
(2042)               Write cu.Cnt = 312
(2042)               Write PHYSPG = 0ed
(2044) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2044)               Read Const[1] = 0000000000000000
(2044)               Write UREG = 0003b4ed
(2044)               Write PageReprio[237] = 0
(2046) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2046)               Read Const[103] = 0000000000000001
(2048) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2048)               Read Const[103] = 0000000000000001
(2050) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2050)               Read Const[26] = 0000000000000400
(2050)               Write alu.WR2 = 000000000003b8ee
(2050)               Write cu.Cnt = 311
(2050)               Write PHYSPG = 0ee
(2052) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2052)               Read Const[1] = 0000000000000000
(2052)               Write UREG = 0003b8ee
(2052)               Write PageReprio[238] = 0
(2054) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2054)               Read Const[103] = 0000000000000001
(2056) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2056)               Read Const[103] = 0000000000000001
(2058) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2058)               Read Const[26] = 0000000000000400
(2058)               Write alu.WR2 = 000000000003bcef
(2058)               Write cu.Cnt = 310
(2058)               Write PHYSPG = 0ef
(2060) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2060)               Read Const[1] = 0000000000000000
(2060)               Write UREG = 0003bcef
(2060)               Write PageReprio[239] = 0
(2062) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2062)               Read Const[103] = 0000000000000001
(2064) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2064)               Read Const[103] = 0000000000000001
(2066) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2066)               Read Const[26] = 0000000000000400
(2066)               Write alu.WR2 = 000000000003c0f0
(2066)               Write cu.Cnt = 30f
(2066)               Write PHYSPG = 0f0
(2068) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2068)               Read Const[1] = 0000000000000000
(2068)               Write UREG = 0003c0f0
(2068)               Write PageReprio[240] = 0
(2070) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2070)               Read Const[103] = 0000000000000001
(2072) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2072)               Read Const[103] = 0000000000000001
(2074) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2074)               Read Const[26] = 0000000000000400
(2074)               Write alu.WR2 = 000000000003c4f1
(2074)               Write cu.Cnt = 30e
(2074)               Write PHYSPG = 0f1
(2076) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2076)               Read Const[1] = 0000000000000000
(2076)               Write UREG = 0003c4f1
(2076)               Write PageReprio[241] = 0
(2078) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2078)               Read Const[103] = 0000000000000001
(2080) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2080)               Read Const[103] = 0000000000000001
(2082) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2082)               Read Const[26] = 0000000000000400
(2082)               Write alu.WR2 = 000000000003c8f2
(2082)               Write cu.Cnt = 30d
(2082)               Write PHYSPG = 0f2
(2084) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2084)               Read Const[1] = 0000000000000000
(2084)               Write UREG = 0003c8f2
(2084)               Write PageReprio[242] = 0
(2086) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2086)               Read Const[103] = 0000000000000001
(2088) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2088)               Read Const[103] = 0000000000000001
(2090) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2090)               Read Const[26] = 0000000000000400
(2090)               Write alu.WR2 = 000000000003ccf3
(2090)               Write cu.Cnt = 30c
(2090)               Write PHYSPG = 0f3
(2092) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2092)               Read Const[1] = 0000000000000000
(2092)               Write UREG = 0003ccf3
(2092)               Write PageReprio[243] = 0
(2094) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2094)               Read Const[103] = 0000000000000001
(2096) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2096)               Read Const[103] = 0000000000000001
(2098) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2098)               Read Const[26] = 0000000000000400
(2098)               Write alu.WR2 = 000000000003d0f4
(2098)               Write cu.Cnt = 30b
(2098)               Write PHYSPG = 0f4
(2100) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2100)               Read Const[1] = 0000000000000000
(2100)               Write UREG = 0003d0f4
(2100)               Write PageReprio[244] = 0
(2102) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2102)               Read Const[103] = 0000000000000001
(2104) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2104)               Read Const[103] = 0000000000000001
(2106) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2106)               Read Const[26] = 0000000000000400
(2106)               Write alu.WR2 = 000000000003d4f5
(2106)               Write cu.Cnt = 30a
(2106)               Write PHYSPG = 0f5
(2108) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2108)               Read Const[1] = 0000000000000000
(2108)               Write UREG = 0003d4f5
(2108)               Write PageReprio[245] = 0
(2110) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2110)               Read Const[103] = 0000000000000001
(2112) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2112)               Read Const[103] = 0000000000000001
(2114) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2114)               Read Const[26] = 0000000000000400
(2114)               Write alu.WR2 = 000000000003d8f6
(2114)               Write cu.Cnt = 309
(2114)               Write PHYSPG = 0f6
(2116) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2116)               Read Const[1] = 0000000000000000
(2116)               Write UREG = 0003d8f6
(2116)               Write PageReprio[246] = 0
(2118) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2118)               Read Const[103] = 0000000000000001
(2120) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2120)               Read Const[103] = 0000000000000001
(2122) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2122)               Read Const[26] = 0000000000000400
(2122)               Write alu.WR2 = 000000000003dcf7
(2122)               Write cu.Cnt = 308
(2122)               Write PHYSPG = 0f7
(2124) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2124)               Read Const[1] = 0000000000000000
(2124)               Write UREG = 0003dcf7
(2124)               Write PageReprio[247] = 0
(2126) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2126)               Read Const[103] = 0000000000000001
(2128) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2128)               Read Const[103] = 0000000000000001
(2130) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2130)               Read Const[26] = 0000000000000400
(2130)               Write alu.WR2 = 000000000003e0f8
(2130)               Write cu.Cnt = 307
(2130)               Write PHYSPG = 0f8
(2132) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2132)               Read Const[1] = 0000000000000000
(2132)               Write UREG = 0003e0f8
(2132)               Write PageReprio[248] = 0
(2134) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2134)               Read Const[103] = 0000000000000001
(2136) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2136)               Read Const[103] = 0000000000000001
(2138) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2138)               Read Const[26] = 0000000000000400
(2138)               Write alu.WR2 = 000000000003e4f9
(2138)               Write cu.Cnt = 306
(2138)               Write PHYSPG = 0f9
(2140) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2140)               Read Const[1] = 0000000000000000
(2140)               Write UREG = 0003e4f9
(2140)               Write PageReprio[249] = 0
(2142) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2142)               Read Const[103] = 0000000000000001
(2144) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2144)               Read Const[103] = 0000000000000001
(2146) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2146)               Read Const[26] = 0000000000000400
(2146)               Write alu.WR2 = 000000000003e8fa
(2146)               Write cu.Cnt = 305
(2146)               Write PHYSPG = 0fa
(2148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2148)               Read Const[1] = 0000000000000000
(2148)               Write UREG = 0003e8fa
(2148)               Write PageReprio[250] = 0
(2150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2150)               Read Const[103] = 0000000000000001
(2152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2152)               Read Const[103] = 0000000000000001
(2154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2154)               Read Const[26] = 0000000000000400
(2154)               Write alu.WR2 = 000000000003ecfb
(2154)               Write cu.Cnt = 304
(2154)               Write PHYSPG = 0fb
(2156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2156)               Read Const[1] = 0000000000000000
(2156)               Write UREG = 0003ecfb
(2156)               Write PageReprio[251] = 0
(2158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2158)               Read Const[103] = 0000000000000001
(2160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2160)               Read Const[103] = 0000000000000001
(2162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2162)               Read Const[26] = 0000000000000400
(2162)               Write alu.WR2 = 000000000003f0fc
(2162)               Write cu.Cnt = 303
(2162)               Write PHYSPG = 0fc
(2164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2164)               Read Const[1] = 0000000000000000
(2164)               Write UREG = 0003f0fc
(2164)               Write PageReprio[252] = 0
(2166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2166)               Read Const[103] = 0000000000000001
(2168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2168)               Read Const[103] = 0000000000000001
(2170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2170)               Read Const[26] = 0000000000000400
(2170)               Write alu.WR2 = 000000000003f4fd
(2170)               Write cu.Cnt = 302
(2170)               Write PHYSPG = 0fd
(2172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2172)               Read Const[1] = 0000000000000000
(2172)               Write UREG = 0003f4fd
(2172)               Write PageReprio[253] = 0
(2174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2174)               Read Const[103] = 0000000000000001
(2176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2176)               Read Const[103] = 0000000000000001
(2178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2178)               Read Const[26] = 0000000000000400
(2178)               Write alu.WR2 = 000000000003f8fe
(2178)               Write cu.Cnt = 301
(2178)               Write PHYSPG = 0fe
(2180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2180)               Read Const[1] = 0000000000000000
(2180)               Write UREG = 0003f8fe
(2180)               Write PageReprio[254] = 0
(2182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2182)               Read Const[103] = 0000000000000001
(2184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2184)               Read Const[103] = 0000000000000001
(2186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2186)               Read Const[26] = 0000000000000400
(2186)               Write alu.WR2 = 000000000003fcff
(2186)               Write cu.Cnt = 300
(2186)               Write PHYSPG = 0ff
(2188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2188)               Read Const[1] = 0000000000000000
(2188)               Write UREG = 0003fcff
(2188)               Write PageReprio[255] = 0
(2190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2190)               Read Const[103] = 0000000000000001
(2192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2192)               Read Const[103] = 0000000000000001
(2194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2194)               Read Const[26] = 0000000000000400
(2194)               Write alu.WR2 = 0000000000040100
(2194)               Write cu.Cnt = 2ff
(2194)               Write PHYSPG = 100
(2196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2196)               Read Const[1] = 0000000000000000
(2196)               Write UREG = 00040100
(2196)               Write PageReprio[256] = 0
(2198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2198)               Read Const[103] = 0000000000000001
(2200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2200)               Read Const[103] = 0000000000000001
(2202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2202)               Read Const[26] = 0000000000000400
(2202)               Write alu.WR2 = 0000000000040501
(2202)               Write cu.Cnt = 2fe
(2202)               Write PHYSPG = 101
(2204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2204)               Read Const[1] = 0000000000000000
(2204)               Write UREG = 00040501
(2204)               Write PageReprio[257] = 0
(2206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2206)               Read Const[103] = 0000000000000001
(2208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2208)               Read Const[103] = 0000000000000001
(2210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2210)               Read Const[26] = 0000000000000400
(2210)               Write alu.WR2 = 0000000000040902
(2210)               Write cu.Cnt = 2fd
(2210)               Write PHYSPG = 102
(2212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2212)               Read Const[1] = 0000000000000000
(2212)               Write UREG = 00040902
(2212)               Write PageReprio[258] = 0
(2214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2214)               Read Const[103] = 0000000000000001
(2216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2216)               Read Const[103] = 0000000000000001
(2218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2218)               Read Const[26] = 0000000000000400
(2218)               Write alu.WR2 = 0000000000040d03
(2218)               Write cu.Cnt = 2fc
(2218)               Write PHYSPG = 103
(2220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2220)               Read Const[1] = 0000000000000000
(2220)               Write UREG = 00040d03
(2220)               Write PageReprio[259] = 0
(2222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2222)               Read Const[103] = 0000000000000001
(2224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2224)               Read Const[103] = 0000000000000001
(2226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2226)               Read Const[26] = 0000000000000400
(2226)               Write alu.WR2 = 0000000000041104
(2226)               Write cu.Cnt = 2fb
(2226)               Write PHYSPG = 104
(2228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2228)               Read Const[1] = 0000000000000000
(2228)               Write UREG = 00041104
(2228)               Write PageReprio[260] = 0
(2230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2230)               Read Const[103] = 0000000000000001
(2232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2232)               Read Const[103] = 0000000000000001
(2234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2234)               Read Const[26] = 0000000000000400
(2234)               Write alu.WR2 = 0000000000041505
(2234)               Write cu.Cnt = 2fa
(2234)               Write PHYSPG = 105
(2236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2236)               Read Const[1] = 0000000000000000
(2236)               Write UREG = 00041505
(2236)               Write PageReprio[261] = 0
(2238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2238)               Read Const[103] = 0000000000000001
(2240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2240)               Read Const[103] = 0000000000000001
(2242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2242)               Read Const[26] = 0000000000000400
(2242)               Write alu.WR2 = 0000000000041906
(2242)               Write cu.Cnt = 2f9
(2242)               Write PHYSPG = 106
(2244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2244)               Read Const[1] = 0000000000000000
(2244)               Write UREG = 00041906
(2244)               Write PageReprio[262] = 0
(2246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2246)               Read Const[103] = 0000000000000001
(2248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2248)               Read Const[103] = 0000000000000001
(2250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2250)               Read Const[26] = 0000000000000400
(2250)               Write alu.WR2 = 0000000000041d07
(2250)               Write cu.Cnt = 2f8
(2250)               Write PHYSPG = 107
(2252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2252)               Read Const[1] = 0000000000000000
(2252)               Write UREG = 00041d07
(2252)               Write PageReprio[263] = 0
(2254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2254)               Read Const[103] = 0000000000000001
(2256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2256)               Read Const[103] = 0000000000000001
(2258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2258)               Read Const[26] = 0000000000000400
(2258)               Write alu.WR2 = 0000000000042108
(2258)               Write cu.Cnt = 2f7
(2258)               Write PHYSPG = 108
(2260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2260)               Read Const[1] = 0000000000000000
(2260)               Write UREG = 00042108
(2260)               Write PageReprio[264] = 0
(2262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2262)               Read Const[103] = 0000000000000001
(2264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2264)               Read Const[103] = 0000000000000001
(2266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2266)               Read Const[26] = 0000000000000400
(2266)               Write alu.WR2 = 0000000000042509
(2266)               Write cu.Cnt = 2f6
(2266)               Write PHYSPG = 109
(2268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2268)               Read Const[1] = 0000000000000000
(2268)               Write UREG = 00042509
(2268)               Write PageReprio[265] = 0
(2270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2270)               Read Const[103] = 0000000000000001
(2272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2272)               Read Const[103] = 0000000000000001
(2274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2274)               Read Const[26] = 0000000000000400
(2274)               Write alu.WR2 = 000000000004290a
(2274)               Write cu.Cnt = 2f5
(2274)               Write PHYSPG = 10a
(2276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2276)               Read Const[1] = 0000000000000000
(2276)               Write UREG = 0004290a
(2276)               Write PageReprio[266] = 0
(2278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2278)               Read Const[103] = 0000000000000001
(2280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2280)               Read Const[103] = 0000000000000001
(2282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2282)               Read Const[26] = 0000000000000400
(2282)               Write alu.WR2 = 0000000000042d0b
(2282)               Write cu.Cnt = 2f4
(2282)               Write PHYSPG = 10b
(2284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2284)               Read Const[1] = 0000000000000000
(2284)               Write UREG = 00042d0b
(2284)               Write PageReprio[267] = 0
(2286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2286)               Read Const[103] = 0000000000000001
(2288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2288)               Read Const[103] = 0000000000000001
(2290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2290)               Read Const[26] = 0000000000000400
(2290)               Write alu.WR2 = 000000000004310c
(2290)               Write cu.Cnt = 2f3
(2290)               Write PHYSPG = 10c
(2292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2292)               Read Const[1] = 0000000000000000
(2292)               Write UREG = 0004310c
(2292)               Write PageReprio[268] = 0
(2294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2294)               Read Const[103] = 0000000000000001
(2296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2296)               Read Const[103] = 0000000000000001
(2298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2298)               Read Const[26] = 0000000000000400
(2298)               Write alu.WR2 = 000000000004350d
(2298)               Write cu.Cnt = 2f2
(2298)               Write PHYSPG = 10d
(2300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2300)               Read Const[1] = 0000000000000000
(2300)               Write UREG = 0004350d
(2300)               Write PageReprio[269] = 0
(2302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2302)               Read Const[103] = 0000000000000001
(2304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2304)               Read Const[103] = 0000000000000001
(2306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2306)               Read Const[26] = 0000000000000400
(2306)               Write alu.WR2 = 000000000004390e
(2306)               Write cu.Cnt = 2f1
(2306)               Write PHYSPG = 10e
(2308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2308)               Read Const[1] = 0000000000000000
(2308)               Write UREG = 0004390e
(2308)               Write PageReprio[270] = 0
(2310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2310)               Read Const[103] = 0000000000000001
(2312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2312)               Read Const[103] = 0000000000000001
(2314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2314)               Read Const[26] = 0000000000000400
(2314)               Write alu.WR2 = 0000000000043d0f
(2314)               Write cu.Cnt = 2f0
(2314)               Write PHYSPG = 10f
(2316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2316)               Read Const[1] = 0000000000000000
(2316)               Write UREG = 00043d0f
(2316)               Write PageReprio[271] = 0
(2318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2318)               Read Const[103] = 0000000000000001
(2320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2320)               Read Const[103] = 0000000000000001
(2322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2322)               Read Const[26] = 0000000000000400
(2322)               Write alu.WR2 = 0000000000044110
(2322)               Write cu.Cnt = 2ef
(2322)               Write PHYSPG = 110
(2324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2324)               Read Const[1] = 0000000000000000
(2324)               Write UREG = 00044110
(2324)               Write PageReprio[272] = 0
(2326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2326)               Read Const[103] = 0000000000000001
(2328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2328)               Read Const[103] = 0000000000000001
(2330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2330)               Read Const[26] = 0000000000000400
(2330)               Write alu.WR2 = 0000000000044511
(2330)               Write cu.Cnt = 2ee
(2330)               Write PHYSPG = 111
(2332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2332)               Read Const[1] = 0000000000000000
(2332)               Write UREG = 00044511
(2332)               Write PageReprio[273] = 0
(2334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2334)               Read Const[103] = 0000000000000001
(2336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2336)               Read Const[103] = 0000000000000001
(2338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2338)               Read Const[26] = 0000000000000400
(2338)               Write alu.WR2 = 0000000000044912
(2338)               Write cu.Cnt = 2ed
(2338)               Write PHYSPG = 112
(2340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2340)               Read Const[1] = 0000000000000000
(2340)               Write UREG = 00044912
(2340)               Write PageReprio[274] = 0
(2342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2342)               Read Const[103] = 0000000000000001
(2344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2344)               Read Const[103] = 0000000000000001
(2346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2346)               Read Const[26] = 0000000000000400
(2346)               Write alu.WR2 = 0000000000044d13
(2346)               Write cu.Cnt = 2ec
(2346)               Write PHYSPG = 113
(2348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2348)               Read Const[1] = 0000000000000000
(2348)               Write UREG = 00044d13
(2348)               Write PageReprio[275] = 0
(2350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2350)               Read Const[103] = 0000000000000001
(2352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2352)               Read Const[103] = 0000000000000001
(2354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2354)               Read Const[26] = 0000000000000400
(2354)               Write alu.WR2 = 0000000000045114
(2354)               Write cu.Cnt = 2eb
(2354)               Write PHYSPG = 114
(2356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2356)               Read Const[1] = 0000000000000000
(2356)               Write UREG = 00045114
(2356)               Write PageReprio[276] = 0
(2358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2358)               Read Const[103] = 0000000000000001
(2360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2360)               Read Const[103] = 0000000000000001
(2362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2362)               Read Const[26] = 0000000000000400
(2362)               Write alu.WR2 = 0000000000045515
(2362)               Write cu.Cnt = 2ea
(2362)               Write PHYSPG = 115
(2364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2364)               Read Const[1] = 0000000000000000
(2364)               Write UREG = 00045515
(2364)               Write PageReprio[277] = 0
(2366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2366)               Read Const[103] = 0000000000000001
(2368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2368)               Read Const[103] = 0000000000000001
(2370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2370)               Read Const[26] = 0000000000000400
(2370)               Write alu.WR2 = 0000000000045916
(2370)               Write cu.Cnt = 2e9
(2370)               Write PHYSPG = 116
(2372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2372)               Read Const[1] = 0000000000000000
(2372)               Write UREG = 00045916
(2372)               Write PageReprio[278] = 0
(2374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2374)               Read Const[103] = 0000000000000001
(2376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2376)               Read Const[103] = 0000000000000001
(2378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2378)               Read Const[26] = 0000000000000400
(2378)               Write alu.WR2 = 0000000000045d17
(2378)               Write cu.Cnt = 2e8
(2378)               Write PHYSPG = 117
(2380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2380)               Read Const[1] = 0000000000000000
(2380)               Write UREG = 00045d17
(2380)               Write PageReprio[279] = 0
(2382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2382)               Read Const[103] = 0000000000000001
(2384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2384)               Read Const[103] = 0000000000000001
(2386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2386)               Read Const[26] = 0000000000000400
(2386)               Write alu.WR2 = 0000000000046118
(2386)               Write cu.Cnt = 2e7
(2386)               Write PHYSPG = 118
(2388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2388)               Read Const[1] = 0000000000000000
(2388)               Write UREG = 00046118
(2388)               Write PageReprio[280] = 0
(2390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2390)               Read Const[103] = 0000000000000001
(2392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2392)               Read Const[103] = 0000000000000001
(2394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2394)               Read Const[26] = 0000000000000400
(2394)               Write alu.WR2 = 0000000000046519
(2394)               Write cu.Cnt = 2e6
(2394)               Write PHYSPG = 119
(2396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2396)               Read Const[1] = 0000000000000000
(2396)               Write UREG = 00046519
(2396)               Write PageReprio[281] = 0
(2398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2398)               Read Const[103] = 0000000000000001
(2400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2400)               Read Const[103] = 0000000000000001
(2402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2402)               Read Const[26] = 0000000000000400
(2402)               Write alu.WR2 = 000000000004691a
(2402)               Write cu.Cnt = 2e5
(2402)               Write PHYSPG = 11a
(2404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2404)               Read Const[1] = 0000000000000000
(2404)               Write UREG = 0004691a
(2404)               Write PageReprio[282] = 0
(2406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2406)               Read Const[103] = 0000000000000001
(2408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2408)               Read Const[103] = 0000000000000001
(2410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2410)               Read Const[26] = 0000000000000400
(2410)               Write alu.WR2 = 0000000000046d1b
(2410)               Write cu.Cnt = 2e4
(2410)               Write PHYSPG = 11b
(2412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2412)               Read Const[1] = 0000000000000000
(2412)               Write UREG = 00046d1b
(2412)               Write PageReprio[283] = 0
(2414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2414)               Read Const[103] = 0000000000000001
(2416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2416)               Read Const[103] = 0000000000000001
(2418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2418)               Read Const[26] = 0000000000000400
(2418)               Write alu.WR2 = 000000000004711c
(2418)               Write cu.Cnt = 2e3
(2418)               Write PHYSPG = 11c
(2420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2420)               Read Const[1] = 0000000000000000
(2420)               Write UREG = 0004711c
(2420)               Write PageReprio[284] = 0
(2422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2422)               Read Const[103] = 0000000000000001
(2424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2424)               Read Const[103] = 0000000000000001
(2426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2426)               Read Const[26] = 0000000000000400
(2426)               Write alu.WR2 = 000000000004751d
(2426)               Write cu.Cnt = 2e2
(2426)               Write PHYSPG = 11d
(2428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2428)               Read Const[1] = 0000000000000000
(2428)               Write UREG = 0004751d
(2428)               Write PageReprio[285] = 0
(2430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2430)               Read Const[103] = 0000000000000001
(2432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2432)               Read Const[103] = 0000000000000001
(2434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2434)               Read Const[26] = 0000000000000400
(2434)               Write alu.WR2 = 000000000004791e
(2434)               Write cu.Cnt = 2e1
(2434)               Write PHYSPG = 11e
(2436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2436)               Read Const[1] = 0000000000000000
(2436)               Write UREG = 0004791e
(2436)               Write PageReprio[286] = 0
(2438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2438)               Read Const[103] = 0000000000000001
(2440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2440)               Read Const[103] = 0000000000000001
(2442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2442)               Read Const[26] = 0000000000000400
(2442)               Write alu.WR2 = 0000000000047d1f
(2442)               Write cu.Cnt = 2e0
(2442)               Write PHYSPG = 11f
(2444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2444)               Read Const[1] = 0000000000000000
(2444)               Write UREG = 00047d1f
(2444)               Write PageReprio[287] = 0
(2446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2446)               Read Const[103] = 0000000000000001
(2448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2448)               Read Const[103] = 0000000000000001
(2450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2450)               Read Const[26] = 0000000000000400
(2450)               Write alu.WR2 = 0000000000048120
(2450)               Write cu.Cnt = 2df
(2450)               Write PHYSPG = 120
(2452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2452)               Read Const[1] = 0000000000000000
(2452)               Write UREG = 00048120
(2452)               Write PageReprio[288] = 0
(2454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2454)               Read Const[103] = 0000000000000001
(2456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2456)               Read Const[103] = 0000000000000001
(2458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2458)               Read Const[26] = 0000000000000400
(2458)               Write alu.WR2 = 0000000000048521
(2458)               Write cu.Cnt = 2de
(2458)               Write PHYSPG = 121
(2460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2460)               Read Const[1] = 0000000000000000
(2460)               Write UREG = 00048521
(2460)               Write PageReprio[289] = 0
(2462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2462)               Read Const[103] = 0000000000000001
(2464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2464)               Read Const[103] = 0000000000000001
(2466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2466)               Read Const[26] = 0000000000000400
(2466)               Write alu.WR2 = 0000000000048922
(2466)               Write cu.Cnt = 2dd
(2466)               Write PHYSPG = 122
(2468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2468)               Read Const[1] = 0000000000000000
(2468)               Write UREG = 00048922
(2468)               Write PageReprio[290] = 0
(2470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2470)               Read Const[103] = 0000000000000001
(2472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2472)               Read Const[103] = 0000000000000001
(2474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2474)               Read Const[26] = 0000000000000400
(2474)               Write alu.WR2 = 0000000000048d23
(2474)               Write cu.Cnt = 2dc
(2474)               Write PHYSPG = 123
(2476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2476)               Read Const[1] = 0000000000000000
(2476)               Write UREG = 00048d23
(2476)               Write PageReprio[291] = 0
(2478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2478)               Read Const[103] = 0000000000000001
(2480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2480)               Read Const[103] = 0000000000000001
(2482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2482)               Read Const[26] = 0000000000000400
(2482)               Write alu.WR2 = 0000000000049124
(2482)               Write cu.Cnt = 2db
(2482)               Write PHYSPG = 124
(2484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2484)               Read Const[1] = 0000000000000000
(2484)               Write UREG = 00049124
(2484)               Write PageReprio[292] = 0
(2486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2486)               Read Const[103] = 0000000000000001
(2488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2488)               Read Const[103] = 0000000000000001
(2490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2490)               Read Const[26] = 0000000000000400
(2490)               Write alu.WR2 = 0000000000049525
(2490)               Write cu.Cnt = 2da
(2490)               Write PHYSPG = 125
(2492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2492)               Read Const[1] = 0000000000000000
(2492)               Write UREG = 00049525
(2492)               Write PageReprio[293] = 0
(2494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2494)               Read Const[103] = 0000000000000001
(2496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2496)               Read Const[103] = 0000000000000001
(2498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2498)               Read Const[26] = 0000000000000400
(2498)               Write alu.WR2 = 0000000000049926
(2498)               Write cu.Cnt = 2d9
(2498)               Write PHYSPG = 126
(2500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2500)               Read Const[1] = 0000000000000000
(2500)               Write UREG = 00049926
(2500)               Write PageReprio[294] = 0
(2502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2502)               Read Const[103] = 0000000000000001
(2504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2504)               Read Const[103] = 0000000000000001
(2506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2506)               Read Const[26] = 0000000000000400
(2506)               Write alu.WR2 = 0000000000049d27
(2506)               Write cu.Cnt = 2d8
(2506)               Write PHYSPG = 127
(2508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2508)               Read Const[1] = 0000000000000000
(2508)               Write UREG = 00049d27
(2508)               Write PageReprio[295] = 0
(2510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2510)               Read Const[103] = 0000000000000001
(2512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2512)               Read Const[103] = 0000000000000001
(2514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2514)               Read Const[26] = 0000000000000400
(2514)               Write alu.WR2 = 000000000004a128
(2514)               Write cu.Cnt = 2d7
(2514)               Write PHYSPG = 128
(2516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2516)               Read Const[1] = 0000000000000000
(2516)               Write UREG = 0004a128
(2516)               Write PageReprio[296] = 0
(2518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2518)               Read Const[103] = 0000000000000001
(2520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2520)               Read Const[103] = 0000000000000001
(2522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2522)               Read Const[26] = 0000000000000400
(2522)               Write alu.WR2 = 000000000004a529
(2522)               Write cu.Cnt = 2d6
(2522)               Write PHYSPG = 129
(2524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2524)               Read Const[1] = 0000000000000000
(2524)               Write UREG = 0004a529
(2524)               Write PageReprio[297] = 0
(2526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2526)               Read Const[103] = 0000000000000001
(2528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2528)               Read Const[103] = 0000000000000001
(2530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2530)               Read Const[26] = 0000000000000400
(2530)               Write alu.WR2 = 000000000004a92a
(2530)               Write cu.Cnt = 2d5
(2530)               Write PHYSPG = 12a
(2532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2532)               Read Const[1] = 0000000000000000
(2532)               Write UREG = 0004a92a
(2532)               Write PageReprio[298] = 0
(2534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2534)               Read Const[103] = 0000000000000001
(2536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2536)               Read Const[103] = 0000000000000001
(2538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2538)               Read Const[26] = 0000000000000400
(2538)               Write alu.WR2 = 000000000004ad2b
(2538)               Write cu.Cnt = 2d4
(2538)               Write PHYSPG = 12b
(2540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2540)               Read Const[1] = 0000000000000000
(2540)               Write UREG = 0004ad2b
(2540)               Write PageReprio[299] = 0
(2542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2542)               Read Const[103] = 0000000000000001
(2544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2544)               Read Const[103] = 0000000000000001
(2546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2546)               Read Const[26] = 0000000000000400
(2546)               Write alu.WR2 = 000000000004b12c
(2546)               Write cu.Cnt = 2d3
(2546)               Write PHYSPG = 12c
(2548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2548)               Read Const[1] = 0000000000000000
(2548)               Write UREG = 0004b12c
(2548)               Write PageReprio[300] = 0
(2550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2550)               Read Const[103] = 0000000000000001
(2552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2552)               Read Const[103] = 0000000000000001
(2554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2554)               Read Const[26] = 0000000000000400
(2554)               Write alu.WR2 = 000000000004b52d
(2554)               Write cu.Cnt = 2d2
(2554)               Write PHYSPG = 12d
(2556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2556)               Read Const[1] = 0000000000000000
(2556)               Write UREG = 0004b52d
(2556)               Write PageReprio[301] = 0
(2558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2558)               Read Const[103] = 0000000000000001
(2560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2560)               Read Const[103] = 0000000000000001
(2562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2562)               Read Const[26] = 0000000000000400
(2562)               Write alu.WR2 = 000000000004b92e
(2562)               Write cu.Cnt = 2d1
(2562)               Write PHYSPG = 12e
(2564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2564)               Read Const[1] = 0000000000000000
(2564)               Write UREG = 0004b92e
(2564)               Write PageReprio[302] = 0
(2566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2566)               Read Const[103] = 0000000000000001
(2568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2568)               Read Const[103] = 0000000000000001
(2570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2570)               Read Const[26] = 0000000000000400
(2570)               Write alu.WR2 = 000000000004bd2f
(2570)               Write cu.Cnt = 2d0
(2570)               Write PHYSPG = 12f
(2572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2572)               Read Const[1] = 0000000000000000
(2572)               Write UREG = 0004bd2f
(2572)               Write PageReprio[303] = 0
(2574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2574)               Read Const[103] = 0000000000000001
(2576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2576)               Read Const[103] = 0000000000000001
(2578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2578)               Read Const[26] = 0000000000000400
(2578)               Write alu.WR2 = 000000000004c130
(2578)               Write cu.Cnt = 2cf
(2578)               Write PHYSPG = 130
(2580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2580)               Read Const[1] = 0000000000000000
(2580)               Write UREG = 0004c130
(2580)               Write PageReprio[304] = 0
(2582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2582)               Read Const[103] = 0000000000000001
(2584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2584)               Read Const[103] = 0000000000000001
(2586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2586)               Read Const[26] = 0000000000000400
(2586)               Write alu.WR2 = 000000000004c531
(2586)               Write cu.Cnt = 2ce
(2586)               Write PHYSPG = 131
(2588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2588)               Read Const[1] = 0000000000000000
(2588)               Write UREG = 0004c531
(2588)               Write PageReprio[305] = 0
(2590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2590)               Read Const[103] = 0000000000000001
(2592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2592)               Read Const[103] = 0000000000000001
(2594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2594)               Read Const[26] = 0000000000000400
(2594)               Write alu.WR2 = 000000000004c932
(2594)               Write cu.Cnt = 2cd
(2594)               Write PHYSPG = 132
(2596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2596)               Read Const[1] = 0000000000000000
(2596)               Write UREG = 0004c932
(2596)               Write PageReprio[306] = 0
(2598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2598)               Read Const[103] = 0000000000000001
(2600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2600)               Read Const[103] = 0000000000000001
(2602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2602)               Read Const[26] = 0000000000000400
(2602)               Write alu.WR2 = 000000000004cd33
(2602)               Write cu.Cnt = 2cc
(2602)               Write PHYSPG = 133
(2604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2604)               Read Const[1] = 0000000000000000
(2604)               Write UREG = 0004cd33
(2604)               Write PageReprio[307] = 0
(2606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2606)               Read Const[103] = 0000000000000001
(2608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2608)               Read Const[103] = 0000000000000001
(2610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2610)               Read Const[26] = 0000000000000400
(2610)               Write alu.WR2 = 000000000004d134
(2610)               Write cu.Cnt = 2cb
(2610)               Write PHYSPG = 134
(2612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2612)               Read Const[1] = 0000000000000000
(2612)               Write UREG = 0004d134
(2612)               Write PageReprio[308] = 0
(2614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2614)               Read Const[103] = 0000000000000001
(2616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2616)               Read Const[103] = 0000000000000001
(2618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2618)               Read Const[26] = 0000000000000400
(2618)               Write alu.WR2 = 000000000004d535
(2618)               Write cu.Cnt = 2ca
(2618)               Write PHYSPG = 135
(2620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2620)               Read Const[1] = 0000000000000000
(2620)               Write UREG = 0004d535
(2620)               Write PageReprio[309] = 0
(2622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2622)               Read Const[103] = 0000000000000001
(2624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2624)               Read Const[103] = 0000000000000001
(2626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2626)               Read Const[26] = 0000000000000400
(2626)               Write alu.WR2 = 000000000004d936
(2626)               Write cu.Cnt = 2c9
(2626)               Write PHYSPG = 136
(2628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2628)               Read Const[1] = 0000000000000000
(2628)               Write UREG = 0004d936
(2628)               Write PageReprio[310] = 0
(2630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2630)               Read Const[103] = 0000000000000001
(2632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2632)               Read Const[103] = 0000000000000001
(2634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2634)               Read Const[26] = 0000000000000400
(2634)               Write alu.WR2 = 000000000004dd37
(2634)               Write cu.Cnt = 2c8
(2634)               Write PHYSPG = 137
(2636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2636)               Read Const[1] = 0000000000000000
(2636)               Write UREG = 0004dd37
(2636)               Write PageReprio[311] = 0
(2638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2638)               Read Const[103] = 0000000000000001
(2640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2640)               Read Const[103] = 0000000000000001
(2642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2642)               Read Const[26] = 0000000000000400
(2642)               Write alu.WR2 = 000000000004e138
(2642)               Write cu.Cnt = 2c7
(2642)               Write PHYSPG = 138
(2644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2644)               Read Const[1] = 0000000000000000
(2644)               Write UREG = 0004e138
(2644)               Write PageReprio[312] = 0
(2646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2646)               Read Const[103] = 0000000000000001
(2648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2648)               Read Const[103] = 0000000000000001
(2650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2650)               Read Const[26] = 0000000000000400
(2650)               Write alu.WR2 = 000000000004e539
(2650)               Write cu.Cnt = 2c6
(2650)               Write PHYSPG = 139
(2652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2652)               Read Const[1] = 0000000000000000
(2652)               Write UREG = 0004e539
(2652)               Write PageReprio[313] = 0
(2654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2654)               Read Const[103] = 0000000000000001
(2656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2656)               Read Const[103] = 0000000000000001
(2658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2658)               Read Const[26] = 0000000000000400
(2658)               Write alu.WR2 = 000000000004e93a
(2658)               Write cu.Cnt = 2c5
(2658)               Write PHYSPG = 13a
(2660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2660)               Read Const[1] = 0000000000000000
(2660)               Write UREG = 0004e93a
(2660)               Write PageReprio[314] = 0
(2662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2662)               Read Const[103] = 0000000000000001
(2664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2664)               Read Const[103] = 0000000000000001
(2666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2666)               Read Const[26] = 0000000000000400
(2666)               Write alu.WR2 = 000000000004ed3b
(2666)               Write cu.Cnt = 2c4
(2666)               Write PHYSPG = 13b
(2668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2668)               Read Const[1] = 0000000000000000
(2668)               Write UREG = 0004ed3b
(2668)               Write PageReprio[315] = 0
(2670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2670)               Read Const[103] = 0000000000000001
(2672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2672)               Read Const[103] = 0000000000000001
(2674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2674)               Read Const[26] = 0000000000000400
(2674)               Write alu.WR2 = 000000000004f13c
(2674)               Write cu.Cnt = 2c3
(2674)               Write PHYSPG = 13c
(2676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2676)               Read Const[1] = 0000000000000000
(2676)               Write UREG = 0004f13c
(2676)               Write PageReprio[316] = 0
(2678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2678)               Read Const[103] = 0000000000000001
(2680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2680)               Read Const[103] = 0000000000000001
(2682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2682)               Read Const[26] = 0000000000000400
(2682)               Write alu.WR2 = 000000000004f53d
(2682)               Write cu.Cnt = 2c2
(2682)               Write PHYSPG = 13d
(2684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2684)               Read Const[1] = 0000000000000000
(2684)               Write UREG = 0004f53d
(2684)               Write PageReprio[317] = 0
(2686) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2686)               Read Const[103] = 0000000000000001
(2688) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2688)               Read Const[103] = 0000000000000001
(2690) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2690)               Read Const[26] = 0000000000000400
(2690)               Write alu.WR2 = 000000000004f93e
(2690)               Write cu.Cnt = 2c1
(2690)               Write PHYSPG = 13e
(2692) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2692)               Read Const[1] = 0000000000000000
(2692)               Write UREG = 0004f93e
(2692)               Write PageReprio[318] = 0
(2694) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2694)               Read Const[103] = 0000000000000001
(2696) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2696)               Read Const[103] = 0000000000000001
(2698) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2698)               Read Const[26] = 0000000000000400
(2698)               Write alu.WR2 = 000000000004fd3f
(2698)               Write cu.Cnt = 2c0
(2698)               Write PHYSPG = 13f
(2700) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2700)               Read Const[1] = 0000000000000000
(2700)               Write UREG = 0004fd3f
(2700)               Write PageReprio[319] = 0
(2702) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2702)               Read Const[103] = 0000000000000001
(2704) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2704)               Read Const[103] = 0000000000000001
(2706) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2706)               Read Const[26] = 0000000000000400
(2706)               Write alu.WR2 = 0000000000050140
(2706)               Write cu.Cnt = 2bf
(2706)               Write PHYSPG = 140
(2708) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2708)               Read Const[1] = 0000000000000000
(2708)               Write UREG = 00050140
(2708)               Write PageReprio[320] = 0
(2710) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2710)               Read Const[103] = 0000000000000001
(2712) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2712)               Read Const[103] = 0000000000000001
(2714) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2714)               Read Const[26] = 0000000000000400
(2714)               Write alu.WR2 = 0000000000050541
(2714)               Write cu.Cnt = 2be
(2714)               Write PHYSPG = 141
(2716) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2716)               Read Const[1] = 0000000000000000
(2716)               Write UREG = 00050541
(2716)               Write PageReprio[321] = 0
(2718) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2718)               Read Const[103] = 0000000000000001
(2720) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2720)               Read Const[103] = 0000000000000001
(2722) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2722)               Read Const[26] = 0000000000000400
(2722)               Write alu.WR2 = 0000000000050942
(2722)               Write cu.Cnt = 2bd
(2722)               Write PHYSPG = 142
(2724) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2724)               Read Const[1] = 0000000000000000
(2724)               Write UREG = 00050942
(2724)               Write PageReprio[322] = 0
(2726) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2726)               Read Const[103] = 0000000000000001
(2728) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2728)               Read Const[103] = 0000000000000001
(2730) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2730)               Read Const[26] = 0000000000000400
(2730)               Write alu.WR2 = 0000000000050d43
(2730)               Write cu.Cnt = 2bc
(2730)               Write PHYSPG = 143
(2732) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2732)               Read Const[1] = 0000000000000000
(2732)               Write UREG = 00050d43
(2732)               Write PageReprio[323] = 0
(2734) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2734)               Read Const[103] = 0000000000000001
(2736) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2736)               Read Const[103] = 0000000000000001
(2738) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2738)               Read Const[26] = 0000000000000400
(2738)               Write alu.WR2 = 0000000000051144
(2738)               Write cu.Cnt = 2bb
(2738)               Write PHYSPG = 144
(2740) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2740)               Read Const[1] = 0000000000000000
(2740)               Write UREG = 00051144
(2740)               Write PageReprio[324] = 0
(2742) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2742)               Read Const[103] = 0000000000000001
(2744) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2744)               Read Const[103] = 0000000000000001
(2746) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2746)               Read Const[26] = 0000000000000400
(2746)               Write alu.WR2 = 0000000000051545
(2746)               Write cu.Cnt = 2ba
(2746)               Write PHYSPG = 145
(2748) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2748)               Read Const[1] = 0000000000000000
(2748)               Write UREG = 00051545
(2748)               Write PageReprio[325] = 0
(2750) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2750)               Read Const[103] = 0000000000000001
(2752) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2752)               Read Const[103] = 0000000000000001
(2754) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2754)               Read Const[26] = 0000000000000400
(2754)               Write alu.WR2 = 0000000000051946
(2754)               Write cu.Cnt = 2b9
(2754)               Write PHYSPG = 146
(2756) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2756)               Read Const[1] = 0000000000000000
(2756)               Write UREG = 00051946
(2756)               Write PageReprio[326] = 0
(2758) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2758)               Read Const[103] = 0000000000000001
(2760) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2760)               Read Const[103] = 0000000000000001
(2762) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2762)               Read Const[26] = 0000000000000400
(2762)               Write alu.WR2 = 0000000000051d47
(2762)               Write cu.Cnt = 2b8
(2762)               Write PHYSPG = 147
(2764) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2764)               Read Const[1] = 0000000000000000
(2764)               Write UREG = 00051d47
(2764)               Write PageReprio[327] = 0
(2766) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2766)               Read Const[103] = 0000000000000001
(2768) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2768)               Read Const[103] = 0000000000000001
(2770) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2770)               Read Const[26] = 0000000000000400
(2770)               Write alu.WR2 = 0000000000052148
(2770)               Write cu.Cnt = 2b7
(2770)               Write PHYSPG = 148
(2772) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2772)               Read Const[1] = 0000000000000000
(2772)               Write UREG = 00052148
(2772)               Write PageReprio[328] = 0
(2774) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2774)               Read Const[103] = 0000000000000001
(2776) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2776)               Read Const[103] = 0000000000000001
(2778) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2778)               Read Const[26] = 0000000000000400
(2778)               Write alu.WR2 = 0000000000052549
(2778)               Write cu.Cnt = 2b6
(2778)               Write PHYSPG = 149
(2780) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2780)               Read Const[1] = 0000000000000000
(2780)               Write UREG = 00052549
(2780)               Write PageReprio[329] = 0
(2782) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2782)               Read Const[103] = 0000000000000001
(2784) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2784)               Read Const[103] = 0000000000000001
(2786) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2786)               Read Const[26] = 0000000000000400
(2786)               Write alu.WR2 = 000000000005294a
(2786)               Write cu.Cnt = 2b5
(2786)               Write PHYSPG = 14a
(2788) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2788)               Read Const[1] = 0000000000000000
(2788)               Write UREG = 0005294a
(2788)               Write PageReprio[330] = 0
(2790) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2790)               Read Const[103] = 0000000000000001
(2792) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2792)               Read Const[103] = 0000000000000001
(2794) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2794)               Read Const[26] = 0000000000000400
(2794)               Write alu.WR2 = 0000000000052d4b
(2794)               Write cu.Cnt = 2b4
(2794)               Write PHYSPG = 14b
(2796) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2796)               Read Const[1] = 0000000000000000
(2796)               Write UREG = 00052d4b
(2796)               Write PageReprio[331] = 0
(2798) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2798)               Read Const[103] = 0000000000000001
(2800) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2800)               Read Const[103] = 0000000000000001
(2802) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2802)               Read Const[26] = 0000000000000400
(2802)               Write alu.WR2 = 000000000005314c
(2802)               Write cu.Cnt = 2b3
(2802)               Write PHYSPG = 14c
(2804) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2804)               Read Const[1] = 0000000000000000
(2804)               Write UREG = 0005314c
(2804)               Write PageReprio[332] = 0
(2806) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2806)               Read Const[103] = 0000000000000001
(2808) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2808)               Read Const[103] = 0000000000000001
(2810) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2810)               Read Const[26] = 0000000000000400
(2810)               Write alu.WR2 = 000000000005354d
(2810)               Write cu.Cnt = 2b2
(2810)               Write PHYSPG = 14d
(2812) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2812)               Read Const[1] = 0000000000000000
(2812)               Write UREG = 0005354d
(2812)               Write PageReprio[333] = 0
(2814) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2814)               Read Const[103] = 0000000000000001
(2816) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2816)               Read Const[103] = 0000000000000001
(2818) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2818)               Read Const[26] = 0000000000000400
(2818)               Write alu.WR2 = 000000000005394e
(2818)               Write cu.Cnt = 2b1
(2818)               Write PHYSPG = 14e
(2820) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2820)               Read Const[1] = 0000000000000000
(2820)               Write UREG = 0005394e
(2820)               Write PageReprio[334] = 0
(2822) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2822)               Read Const[103] = 0000000000000001
(2824) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2824)               Read Const[103] = 0000000000000001
(2826) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2826)               Read Const[26] = 0000000000000400
(2826)               Write alu.WR2 = 0000000000053d4f
(2826)               Write cu.Cnt = 2b0
(2826)               Write PHYSPG = 14f
(2828) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2828)               Read Const[1] = 0000000000000000
(2828)               Write UREG = 00053d4f
(2828)               Write PageReprio[335] = 0
(2830) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2830)               Read Const[103] = 0000000000000001
(2832) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2832)               Read Const[103] = 0000000000000001
(2834) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2834)               Read Const[26] = 0000000000000400
(2834)               Write alu.WR2 = 0000000000054150
(2834)               Write cu.Cnt = 2af
(2834)               Write PHYSPG = 150
(2836) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2836)               Read Const[1] = 0000000000000000
(2836)               Write UREG = 00054150
(2836)               Write PageReprio[336] = 0
(2838) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2838)               Read Const[103] = 0000000000000001
(2840) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2840)               Read Const[103] = 0000000000000001
(2842) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2842)               Read Const[26] = 0000000000000400
(2842)               Write alu.WR2 = 0000000000054551
(2842)               Write cu.Cnt = 2ae
(2842)               Write PHYSPG = 151
(2844) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2844)               Read Const[1] = 0000000000000000
(2844)               Write UREG = 00054551
(2844)               Write PageReprio[337] = 0
(2846) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2846)               Read Const[103] = 0000000000000001
(2848) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2848)               Read Const[103] = 0000000000000001
(2850) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2850)               Read Const[26] = 0000000000000400
(2850)               Write alu.WR2 = 0000000000054952
(2850)               Write cu.Cnt = 2ad
(2850)               Write PHYSPG = 152
(2852) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2852)               Read Const[1] = 0000000000000000
(2852)               Write UREG = 00054952
(2852)               Write PageReprio[338] = 0
(2854) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2854)               Read Const[103] = 0000000000000001
(2856) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2856)               Read Const[103] = 0000000000000001
(2858) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2858)               Read Const[26] = 0000000000000400
(2858)               Write alu.WR2 = 0000000000054d53
(2858)               Write cu.Cnt = 2ac
(2858)               Write PHYSPG = 153
(2860) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2860)               Read Const[1] = 0000000000000000
(2860)               Write UREG = 00054d53
(2860)               Write PageReprio[339] = 0
(2862) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2862)               Read Const[103] = 0000000000000001
(2864) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2864)               Read Const[103] = 0000000000000001
(2866) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2866)               Read Const[26] = 0000000000000400
(2866)               Write alu.WR2 = 0000000000055154
(2866)               Write cu.Cnt = 2ab
(2866)               Write PHYSPG = 154
(2868) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2868)               Read Const[1] = 0000000000000000
(2868)               Write UREG = 00055154
(2868)               Write PageReprio[340] = 0
(2870) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2870)               Read Const[103] = 0000000000000001
(2872) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2872)               Read Const[103] = 0000000000000001
(2874) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2874)               Read Const[26] = 0000000000000400
(2874)               Write alu.WR2 = 0000000000055555
(2874)               Write cu.Cnt = 2aa
(2874)               Write PHYSPG = 155
(2876) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2876)               Read Const[1] = 0000000000000000
(2876)               Write UREG = 00055555
(2876)               Write PageReprio[341] = 0
(2878) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2878)               Read Const[103] = 0000000000000001
(2880) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2880)               Read Const[103] = 0000000000000001
(2882) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2882)               Read Const[26] = 0000000000000400
(2882)               Write alu.WR2 = 0000000000055956
(2882)               Write cu.Cnt = 2a9
(2882)               Write PHYSPG = 156
(2884) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2884)               Read Const[1] = 0000000000000000
(2884)               Write UREG = 00055956
(2884)               Write PageReprio[342] = 0
(2886) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2886)               Read Const[103] = 0000000000000001
(2888) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2888)               Read Const[103] = 0000000000000001
(2890) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2890)               Read Const[26] = 0000000000000400
(2890)               Write alu.WR2 = 0000000000055d57
(2890)               Write cu.Cnt = 2a8
(2890)               Write PHYSPG = 157
(2892) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2892)               Read Const[1] = 0000000000000000
(2892)               Write UREG = 00055d57
(2892)               Write PageReprio[343] = 0
(2894) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2894)               Read Const[103] = 0000000000000001
(2896) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2896)               Read Const[103] = 0000000000000001
(2898) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2898)               Read Const[26] = 0000000000000400
(2898)               Write alu.WR2 = 0000000000056158
(2898)               Write cu.Cnt = 2a7
(2898)               Write PHYSPG = 158
(2900) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2900)               Read Const[1] = 0000000000000000
(2900)               Write UREG = 00056158
(2900)               Write PageReprio[344] = 0
(2902) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2902)               Read Const[103] = 0000000000000001
(2904) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2904)               Read Const[103] = 0000000000000001
(2906) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2906)               Read Const[26] = 0000000000000400
(2906)               Write alu.WR2 = 0000000000056559
(2906)               Write cu.Cnt = 2a6
(2906)               Write PHYSPG = 159
(2908) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2908)               Read Const[1] = 0000000000000000
(2908)               Write UREG = 00056559
(2908)               Write PageReprio[345] = 0
(2910) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2910)               Read Const[103] = 0000000000000001
(2912) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2912)               Read Const[103] = 0000000000000001
(2914) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2914)               Read Const[26] = 0000000000000400
(2914)               Write alu.WR2 = 000000000005695a
(2914)               Write cu.Cnt = 2a5
(2914)               Write PHYSPG = 15a
(2916) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2916)               Read Const[1] = 0000000000000000
(2916)               Write UREG = 0005695a
(2916)               Write PageReprio[346] = 0
(2918) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2918)               Read Const[103] = 0000000000000001
(2920) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2920)               Read Const[103] = 0000000000000001
(2922) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2922)               Read Const[26] = 0000000000000400
(2922)               Write alu.WR2 = 0000000000056d5b
(2922)               Write cu.Cnt = 2a4
(2922)               Write PHYSPG = 15b
(2924) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2924)               Read Const[1] = 0000000000000000
(2924)               Write UREG = 00056d5b
(2924)               Write PageReprio[347] = 0
(2926) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2926)               Read Const[103] = 0000000000000001
(2928) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2928)               Read Const[103] = 0000000000000001
(2930) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2930)               Read Const[26] = 0000000000000400
(2930)               Write alu.WR2 = 000000000005715c
(2930)               Write cu.Cnt = 2a3
(2930)               Write PHYSPG = 15c
(2932) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2932)               Read Const[1] = 0000000000000000
(2932)               Write UREG = 0005715c
(2932)               Write PageReprio[348] = 0
(2934) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2934)               Read Const[103] = 0000000000000001
(2936) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2936)               Read Const[103] = 0000000000000001
(2938) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2938)               Read Const[26] = 0000000000000400
(2938)               Write alu.WR2 = 000000000005755d
(2938)               Write cu.Cnt = 2a2
(2938)               Write PHYSPG = 15d
(2940) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2940)               Read Const[1] = 0000000000000000
(2940)               Write UREG = 0005755d
(2940)               Write PageReprio[349] = 0
(2942) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2942)               Read Const[103] = 0000000000000001
(2944) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2944)               Read Const[103] = 0000000000000001
(2946) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2946)               Read Const[26] = 0000000000000400
(2946)               Write alu.WR2 = 000000000005795e
(2946)               Write cu.Cnt = 2a1
(2946)               Write PHYSPG = 15e
(2948) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2948)               Read Const[1] = 0000000000000000
(2948)               Write UREG = 0005795e
(2948)               Write PageReprio[350] = 0
(2950) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2950)               Read Const[103] = 0000000000000001
(2952) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2952)               Read Const[103] = 0000000000000001
(2954) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2954)               Read Const[26] = 0000000000000400
(2954)               Write alu.WR2 = 0000000000057d5f
(2954)               Write cu.Cnt = 2a0
(2954)               Write PHYSPG = 15f
(2956) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2956)               Read Const[1] = 0000000000000000
(2956)               Write UREG = 00057d5f
(2956)               Write PageReprio[351] = 0
(2958) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2958)               Read Const[103] = 0000000000000001
(2960) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2960)               Read Const[103] = 0000000000000001
(2962) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2962)               Read Const[26] = 0000000000000400
(2962)               Write alu.WR2 = 0000000000058160
(2962)               Write cu.Cnt = 29f
(2962)               Write PHYSPG = 160
(2964) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2964)               Read Const[1] = 0000000000000000
(2964)               Write UREG = 00058160
(2964)               Write PageReprio[352] = 0
(2966) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2966)               Read Const[103] = 0000000000000001
(2968) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2968)               Read Const[103] = 0000000000000001
(2970) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2970)               Read Const[26] = 0000000000000400
(2970)               Write alu.WR2 = 0000000000058561
(2970)               Write cu.Cnt = 29e
(2970)               Write PHYSPG = 161
(2972) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2972)               Read Const[1] = 0000000000000000
(2972)               Write UREG = 00058561
(2972)               Write PageReprio[353] = 0
(2974) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2974)               Read Const[103] = 0000000000000001
(2976) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2976)               Read Const[103] = 0000000000000001
(2978) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2978)               Read Const[26] = 0000000000000400
(2978)               Write alu.WR2 = 0000000000058962
(2978)               Write cu.Cnt = 29d
(2978)               Write PHYSPG = 162
(2980) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2980)               Read Const[1] = 0000000000000000
(2980)               Write UREG = 00058962
(2980)               Write PageReprio[354] = 0
(2982) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2982)               Read Const[103] = 0000000000000001
(2984) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2984)               Read Const[103] = 0000000000000001
(2986) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2986)               Read Const[26] = 0000000000000400
(2986)               Write alu.WR2 = 0000000000058d63
(2986)               Write cu.Cnt = 29c
(2986)               Write PHYSPG = 163
(2988) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2988)               Read Const[1] = 0000000000000000
(2988)               Write UREG = 00058d63
(2988)               Write PageReprio[355] = 0
(2990) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2990)               Read Const[103] = 0000000000000001
(2992) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(2992)               Read Const[103] = 0000000000000001
(2994) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(2994)               Read Const[26] = 0000000000000400
(2994)               Write alu.WR2 = 0000000000059164
(2994)               Write cu.Cnt = 29b
(2994)               Write PHYSPG = 164
(2996) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(2996)               Read Const[1] = 0000000000000000
(2996)               Write UREG = 00059164
(2996)               Write PageReprio[356] = 0
(2998) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(2998)               Read Const[103] = 0000000000000001
(3000) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3000)               Read Const[103] = 0000000000000001
(3002) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3002)               Read Const[26] = 0000000000000400
(3002)               Write alu.WR2 = 0000000000059565
(3002)               Write cu.Cnt = 29a
(3002)               Write PHYSPG = 165
(3004) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3004)               Read Const[1] = 0000000000000000
(3004)               Write UREG = 00059565
(3004)               Write PageReprio[357] = 0
(3006) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3006)               Read Const[103] = 0000000000000001
(3008) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3008)               Read Const[103] = 0000000000000001
(3010) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3010)               Read Const[26] = 0000000000000400
(3010)               Write alu.WR2 = 0000000000059966
(3010)               Write cu.Cnt = 299
(3010)               Write PHYSPG = 166
(3012) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3012)               Read Const[1] = 0000000000000000
(3012)               Write UREG = 00059966
(3012)               Write PageReprio[358] = 0
(3014) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3014)               Read Const[103] = 0000000000000001
(3016) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3016)               Read Const[103] = 0000000000000001
(3018) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3018)               Read Const[26] = 0000000000000400
(3018)               Write alu.WR2 = 0000000000059d67
(3018)               Write cu.Cnt = 298
(3018)               Write PHYSPG = 167
(3020) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3020)               Read Const[1] = 0000000000000000
(3020)               Write UREG = 00059d67
(3020)               Write PageReprio[359] = 0
(3022) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3022)               Read Const[103] = 0000000000000001
(3024) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3024)               Read Const[103] = 0000000000000001
(3026) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3026)               Read Const[26] = 0000000000000400
(3026)               Write alu.WR2 = 000000000005a168
(3026)               Write cu.Cnt = 297
(3026)               Write PHYSPG = 168
(3028) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3028)               Read Const[1] = 0000000000000000
(3028)               Write UREG = 0005a168
(3028)               Write PageReprio[360] = 0
(3030) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3030)               Read Const[103] = 0000000000000001
(3032) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3032)               Read Const[103] = 0000000000000001
(3034) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3034)               Read Const[26] = 0000000000000400
(3034)               Write alu.WR2 = 000000000005a569
(3034)               Write cu.Cnt = 296
(3034)               Write PHYSPG = 169
(3036) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3036)               Read Const[1] = 0000000000000000
(3036)               Write UREG = 0005a569
(3036)               Write PageReprio[361] = 0
(3038) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3038)               Read Const[103] = 0000000000000001
(3040) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3040)               Read Const[103] = 0000000000000001
(3042) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3042)               Read Const[26] = 0000000000000400
(3042)               Write alu.WR2 = 000000000005a96a
(3042)               Write cu.Cnt = 295
(3042)               Write PHYSPG = 16a
(3044) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3044)               Read Const[1] = 0000000000000000
(3044)               Write UREG = 0005a96a
(3044)               Write PageReprio[362] = 0
(3046) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3046)               Read Const[103] = 0000000000000001
(3048) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3048)               Read Const[103] = 0000000000000001
(3050) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3050)               Read Const[26] = 0000000000000400
(3050)               Write alu.WR2 = 000000000005ad6b
(3050)               Write cu.Cnt = 294
(3050)               Write PHYSPG = 16b
(3052) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3052)               Read Const[1] = 0000000000000000
(3052)               Write UREG = 0005ad6b
(3052)               Write PageReprio[363] = 0
(3054) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3054)               Read Const[103] = 0000000000000001
(3056) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3056)               Read Const[103] = 0000000000000001
(3058) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3058)               Read Const[26] = 0000000000000400
(3058)               Write alu.WR2 = 000000000005b16c
(3058)               Write cu.Cnt = 293
(3058)               Write PHYSPG = 16c
(3060) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3060)               Read Const[1] = 0000000000000000
(3060)               Write UREG = 0005b16c
(3060)               Write PageReprio[364] = 0
(3062) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3062)               Read Const[103] = 0000000000000001
(3064) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3064)               Read Const[103] = 0000000000000001
(3066) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3066)               Read Const[26] = 0000000000000400
(3066)               Write alu.WR2 = 000000000005b56d
(3066)               Write cu.Cnt = 292
(3066)               Write PHYSPG = 16d
(3068) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3068)               Read Const[1] = 0000000000000000
(3068)               Write UREG = 0005b56d
(3068)               Write PageReprio[365] = 0
(3070) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3070)               Read Const[103] = 0000000000000001
(3072) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3072)               Read Const[103] = 0000000000000001
(3074) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3074)               Read Const[26] = 0000000000000400
(3074)               Write alu.WR2 = 000000000005b96e
(3074)               Write cu.Cnt = 291
(3074)               Write PHYSPG = 16e
(3076) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3076)               Read Const[1] = 0000000000000000
(3076)               Write UREG = 0005b96e
(3076)               Write PageReprio[366] = 0
(3078) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3078)               Read Const[103] = 0000000000000001
(3080) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3080)               Read Const[103] = 0000000000000001
(3082) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3082)               Read Const[26] = 0000000000000400
(3082)               Write alu.WR2 = 000000000005bd6f
(3082)               Write cu.Cnt = 290
(3082)               Write PHYSPG = 16f
(3084) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3084)               Read Const[1] = 0000000000000000
(3084)               Write UREG = 0005bd6f
(3084)               Write PageReprio[367] = 0
(3086) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3086)               Read Const[103] = 0000000000000001
(3088) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3088)               Read Const[103] = 0000000000000001
(3090) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3090)               Read Const[26] = 0000000000000400
(3090)               Write alu.WR2 = 000000000005c170
(3090)               Write cu.Cnt = 28f
(3090)               Write PHYSPG = 170
(3092) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3092)               Read Const[1] = 0000000000000000
(3092)               Write UREG = 0005c170
(3092)               Write PageReprio[368] = 0
(3094) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3094)               Read Const[103] = 0000000000000001
(3096) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3096)               Read Const[103] = 0000000000000001
(3098) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3098)               Read Const[26] = 0000000000000400
(3098)               Write alu.WR2 = 000000000005c571
(3098)               Write cu.Cnt = 28e
(3098)               Write PHYSPG = 171
(3100) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3100)               Read Const[1] = 0000000000000000
(3100)               Write UREG = 0005c571
(3100)               Write PageReprio[369] = 0
(3102) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3102)               Read Const[103] = 0000000000000001
(3104) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3104)               Read Const[103] = 0000000000000001
(3106) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3106)               Read Const[26] = 0000000000000400
(3106)               Write alu.WR2 = 000000000005c972
(3106)               Write cu.Cnt = 28d
(3106)               Write PHYSPG = 172
(3108) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3108)               Read Const[1] = 0000000000000000
(3108)               Write UREG = 0005c972
(3108)               Write PageReprio[370] = 0
(3110) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3110)               Read Const[103] = 0000000000000001
(3112) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3112)               Read Const[103] = 0000000000000001
(3114) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3114)               Read Const[26] = 0000000000000400
(3114)               Write alu.WR2 = 000000000005cd73
(3114)               Write cu.Cnt = 28c
(3114)               Write PHYSPG = 173
(3116) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3116)               Read Const[1] = 0000000000000000
(3116)               Write UREG = 0005cd73
(3116)               Write PageReprio[371] = 0
(3118) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3118)               Read Const[103] = 0000000000000001
(3120) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3120)               Read Const[103] = 0000000000000001
(3122) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3122)               Read Const[26] = 0000000000000400
(3122)               Write alu.WR2 = 000000000005d174
(3122)               Write cu.Cnt = 28b
(3122)               Write PHYSPG = 174
(3124) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3124)               Read Const[1] = 0000000000000000
(3124)               Write UREG = 0005d174
(3124)               Write PageReprio[372] = 0
(3126) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3126)               Read Const[103] = 0000000000000001
(3128) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3128)               Read Const[103] = 0000000000000001
(3130) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3130)               Read Const[26] = 0000000000000400
(3130)               Write alu.WR2 = 000000000005d575
(3130)               Write cu.Cnt = 28a
(3130)               Write PHYSPG = 175
(3132) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3132)               Read Const[1] = 0000000000000000
(3132)               Write UREG = 0005d575
(3132)               Write PageReprio[373] = 0
(3134) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3134)               Read Const[103] = 0000000000000001
(3136) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3136)               Read Const[103] = 0000000000000001
(3138) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3138)               Read Const[26] = 0000000000000400
(3138)               Write alu.WR2 = 000000000005d976
(3138)               Write cu.Cnt = 289
(3138)               Write PHYSPG = 176
(3140) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3140)               Read Const[1] = 0000000000000000
(3140)               Write UREG = 0005d976
(3140)               Write PageReprio[374] = 0
(3142) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3142)               Read Const[103] = 0000000000000001
(3144) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3144)               Read Const[103] = 0000000000000001
(3146) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3146)               Read Const[26] = 0000000000000400
(3146)               Write alu.WR2 = 000000000005dd77
(3146)               Write cu.Cnt = 288
(3146)               Write PHYSPG = 177
(3148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3148)               Read Const[1] = 0000000000000000
(3148)               Write UREG = 0005dd77
(3148)               Write PageReprio[375] = 0
(3150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3150)               Read Const[103] = 0000000000000001
(3152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3152)               Read Const[103] = 0000000000000001
(3154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3154)               Read Const[26] = 0000000000000400
(3154)               Write alu.WR2 = 000000000005e178
(3154)               Write cu.Cnt = 287
(3154)               Write PHYSPG = 178
(3156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3156)               Read Const[1] = 0000000000000000
(3156)               Write UREG = 0005e178
(3156)               Write PageReprio[376] = 0
(3158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3158)               Read Const[103] = 0000000000000001
(3160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3160)               Read Const[103] = 0000000000000001
(3162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3162)               Read Const[26] = 0000000000000400
(3162)               Write alu.WR2 = 000000000005e579
(3162)               Write cu.Cnt = 286
(3162)               Write PHYSPG = 179
(3164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3164)               Read Const[1] = 0000000000000000
(3164)               Write UREG = 0005e579
(3164)               Write PageReprio[377] = 0
(3166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3166)               Read Const[103] = 0000000000000001
(3168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3168)               Read Const[103] = 0000000000000001
(3170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3170)               Read Const[26] = 0000000000000400
(3170)               Write alu.WR2 = 000000000005e97a
(3170)               Write cu.Cnt = 285
(3170)               Write PHYSPG = 17a
(3172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3172)               Read Const[1] = 0000000000000000
(3172)               Write UREG = 0005e97a
(3172)               Write PageReprio[378] = 0
(3174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3174)               Read Const[103] = 0000000000000001
(3176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3176)               Read Const[103] = 0000000000000001
(3178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3178)               Read Const[26] = 0000000000000400
(3178)               Write alu.WR2 = 000000000005ed7b
(3178)               Write cu.Cnt = 284
(3178)               Write PHYSPG = 17b
(3180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3180)               Read Const[1] = 0000000000000000
(3180)               Write UREG = 0005ed7b
(3180)               Write PageReprio[379] = 0
(3182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3182)               Read Const[103] = 0000000000000001
(3184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3184)               Read Const[103] = 0000000000000001
(3186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3186)               Read Const[26] = 0000000000000400
(3186)               Write alu.WR2 = 000000000005f17c
(3186)               Write cu.Cnt = 283
(3186)               Write PHYSPG = 17c
(3188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3188)               Read Const[1] = 0000000000000000
(3188)               Write UREG = 0005f17c
(3188)               Write PageReprio[380] = 0
(3190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3190)               Read Const[103] = 0000000000000001
(3192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3192)               Read Const[103] = 0000000000000001
(3194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3194)               Read Const[26] = 0000000000000400
(3194)               Write alu.WR2 = 000000000005f57d
(3194)               Write cu.Cnt = 282
(3194)               Write PHYSPG = 17d
(3196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3196)               Read Const[1] = 0000000000000000
(3196)               Write UREG = 0005f57d
(3196)               Write PageReprio[381] = 0
(3198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3198)               Read Const[103] = 0000000000000001
(3200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3200)               Read Const[103] = 0000000000000001
(3202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3202)               Read Const[26] = 0000000000000400
(3202)               Write alu.WR2 = 000000000005f97e
(3202)               Write cu.Cnt = 281
(3202)               Write PHYSPG = 17e
(3204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3204)               Read Const[1] = 0000000000000000
(3204)               Write UREG = 0005f97e
(3204)               Write PageReprio[382] = 0
(3206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3206)               Read Const[103] = 0000000000000001
(3208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3208)               Read Const[103] = 0000000000000001
(3210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3210)               Read Const[26] = 0000000000000400
(3210)               Write alu.WR2 = 000000000005fd7f
(3210)               Write cu.Cnt = 280
(3210)               Write PHYSPG = 17f
(3212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3212)               Read Const[1] = 0000000000000000
(3212)               Write UREG = 0005fd7f
(3212)               Write PageReprio[383] = 0
(3214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3214)               Read Const[103] = 0000000000000001
(3216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3216)               Read Const[103] = 0000000000000001
(3218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3218)               Read Const[26] = 0000000000000400
(3218)               Write alu.WR2 = 0000000000060180
(3218)               Write cu.Cnt = 27f
(3218)               Write PHYSPG = 180
(3220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3220)               Read Const[1] = 0000000000000000
(3220)               Write UREG = 00060180
(3220)               Write PageReprio[384] = 0
(3222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3222)               Read Const[103] = 0000000000000001
(3224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3224)               Read Const[103] = 0000000000000001
(3226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3226)               Read Const[26] = 0000000000000400
(3226)               Write alu.WR2 = 0000000000060581
(3226)               Write cu.Cnt = 27e
(3226)               Write PHYSPG = 181
(3228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3228)               Read Const[1] = 0000000000000000
(3228)               Write UREG = 00060581
(3228)               Write PageReprio[385] = 0
(3230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3230)               Read Const[103] = 0000000000000001
(3232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3232)               Read Const[103] = 0000000000000001
(3234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3234)               Read Const[26] = 0000000000000400
(3234)               Write alu.WR2 = 0000000000060982
(3234)               Write cu.Cnt = 27d
(3234)               Write PHYSPG = 182
(3236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3236)               Read Const[1] = 0000000000000000
(3236)               Write UREG = 00060982
(3236)               Write PageReprio[386] = 0
(3238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3238)               Read Const[103] = 0000000000000001
(3240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3240)               Read Const[103] = 0000000000000001
(3242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3242)               Read Const[26] = 0000000000000400
(3242)               Write alu.WR2 = 0000000000060d83
(3242)               Write cu.Cnt = 27c
(3242)               Write PHYSPG = 183
(3244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3244)               Read Const[1] = 0000000000000000
(3244)               Write UREG = 00060d83
(3244)               Write PageReprio[387] = 0
(3246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3246)               Read Const[103] = 0000000000000001
(3248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3248)               Read Const[103] = 0000000000000001
(3250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3250)               Read Const[26] = 0000000000000400
(3250)               Write alu.WR2 = 0000000000061184
(3250)               Write cu.Cnt = 27b
(3250)               Write PHYSPG = 184
(3252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3252)               Read Const[1] = 0000000000000000
(3252)               Write UREG = 00061184
(3252)               Write PageReprio[388] = 0
(3254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3254)               Read Const[103] = 0000000000000001
(3256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3256)               Read Const[103] = 0000000000000001
(3258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3258)               Read Const[26] = 0000000000000400
(3258)               Write alu.WR2 = 0000000000061585
(3258)               Write cu.Cnt = 27a
(3258)               Write PHYSPG = 185
(3260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3260)               Read Const[1] = 0000000000000000
(3260)               Write UREG = 00061585
(3260)               Write PageReprio[389] = 0
(3262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3262)               Read Const[103] = 0000000000000001
(3264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3264)               Read Const[103] = 0000000000000001
(3266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3266)               Read Const[26] = 0000000000000400
(3266)               Write alu.WR2 = 0000000000061986
(3266)               Write cu.Cnt = 279
(3266)               Write PHYSPG = 186
(3268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3268)               Read Const[1] = 0000000000000000
(3268)               Write UREG = 00061986
(3268)               Write PageReprio[390] = 0
(3270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3270)               Read Const[103] = 0000000000000001
(3272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3272)               Read Const[103] = 0000000000000001
(3274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3274)               Read Const[26] = 0000000000000400
(3274)               Write alu.WR2 = 0000000000061d87
(3274)               Write cu.Cnt = 278
(3274)               Write PHYSPG = 187
(3276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3276)               Read Const[1] = 0000000000000000
(3276)               Write UREG = 00061d87
(3276)               Write PageReprio[391] = 0
(3278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3278)               Read Const[103] = 0000000000000001
(3280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3280)               Read Const[103] = 0000000000000001
(3282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3282)               Read Const[26] = 0000000000000400
(3282)               Write alu.WR2 = 0000000000062188
(3282)               Write cu.Cnt = 277
(3282)               Write PHYSPG = 188
(3284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3284)               Read Const[1] = 0000000000000000
(3284)               Write UREG = 00062188
(3284)               Write PageReprio[392] = 0
(3286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3286)               Read Const[103] = 0000000000000001
(3288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3288)               Read Const[103] = 0000000000000001
(3290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3290)               Read Const[26] = 0000000000000400
(3290)               Write alu.WR2 = 0000000000062589
(3290)               Write cu.Cnt = 276
(3290)               Write PHYSPG = 189
(3292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3292)               Read Const[1] = 0000000000000000
(3292)               Write UREG = 00062589
(3292)               Write PageReprio[393] = 0
(3294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3294)               Read Const[103] = 0000000000000001
(3296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3296)               Read Const[103] = 0000000000000001
(3298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3298)               Read Const[26] = 0000000000000400
(3298)               Write alu.WR2 = 000000000006298a
(3298)               Write cu.Cnt = 275
(3298)               Write PHYSPG = 18a
(3300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3300)               Read Const[1] = 0000000000000000
(3300)               Write UREG = 0006298a
(3300)               Write PageReprio[394] = 0
(3302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3302)               Read Const[103] = 0000000000000001
(3304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3304)               Read Const[103] = 0000000000000001
(3306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3306)               Read Const[26] = 0000000000000400
(3306)               Write alu.WR2 = 0000000000062d8b
(3306)               Write cu.Cnt = 274
(3306)               Write PHYSPG = 18b
(3308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3308)               Read Const[1] = 0000000000000000
(3308)               Write UREG = 00062d8b
(3308)               Write PageReprio[395] = 0
(3310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3310)               Read Const[103] = 0000000000000001
(3312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3312)               Read Const[103] = 0000000000000001
(3314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3314)               Read Const[26] = 0000000000000400
(3314)               Write alu.WR2 = 000000000006318c
(3314)               Write cu.Cnt = 273
(3314)               Write PHYSPG = 18c
(3316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3316)               Read Const[1] = 0000000000000000
(3316)               Write UREG = 0006318c
(3316)               Write PageReprio[396] = 0
(3318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3318)               Read Const[103] = 0000000000000001
(3320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3320)               Read Const[103] = 0000000000000001
(3322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3322)               Read Const[26] = 0000000000000400
(3322)               Write alu.WR2 = 000000000006358d
(3322)               Write cu.Cnt = 272
(3322)               Write PHYSPG = 18d
(3324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3324)               Read Const[1] = 0000000000000000
(3324)               Write UREG = 0006358d
(3324)               Write PageReprio[397] = 0
(3326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3326)               Read Const[103] = 0000000000000001
(3328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3328)               Read Const[103] = 0000000000000001
(3330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3330)               Read Const[26] = 0000000000000400
(3330)               Write alu.WR2 = 000000000006398e
(3330)               Write cu.Cnt = 271
(3330)               Write PHYSPG = 18e
(3332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3332)               Read Const[1] = 0000000000000000
(3332)               Write UREG = 0006398e
(3332)               Write PageReprio[398] = 0
(3334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3334)               Read Const[103] = 0000000000000001
(3336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3336)               Read Const[103] = 0000000000000001
(3338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3338)               Read Const[26] = 0000000000000400
(3338)               Write alu.WR2 = 0000000000063d8f
(3338)               Write cu.Cnt = 270
(3338)               Write PHYSPG = 18f
(3340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3340)               Read Const[1] = 0000000000000000
(3340)               Write UREG = 00063d8f
(3340)               Write PageReprio[399] = 0
(3342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3342)               Read Const[103] = 0000000000000001
(3344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3344)               Read Const[103] = 0000000000000001
(3346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3346)               Read Const[26] = 0000000000000400
(3346)               Write alu.WR2 = 0000000000064190
(3346)               Write cu.Cnt = 26f
(3346)               Write PHYSPG = 190
(3348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3348)               Read Const[1] = 0000000000000000
(3348)               Write UREG = 00064190
(3348)               Write PageReprio[400] = 0
(3350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3350)               Read Const[103] = 0000000000000001
(3352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3352)               Read Const[103] = 0000000000000001
(3354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3354)               Read Const[26] = 0000000000000400
(3354)               Write alu.WR2 = 0000000000064591
(3354)               Write cu.Cnt = 26e
(3354)               Write PHYSPG = 191
(3356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3356)               Read Const[1] = 0000000000000000
(3356)               Write UREG = 00064591
(3356)               Write PageReprio[401] = 0
(3358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3358)               Read Const[103] = 0000000000000001
(3360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3360)               Read Const[103] = 0000000000000001
(3362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3362)               Read Const[26] = 0000000000000400
(3362)               Write alu.WR2 = 0000000000064992
(3362)               Write cu.Cnt = 26d
(3362)               Write PHYSPG = 192
(3364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3364)               Read Const[1] = 0000000000000000
(3364)               Write UREG = 00064992
(3364)               Write PageReprio[402] = 0
(3366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3366)               Read Const[103] = 0000000000000001
(3368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3368)               Read Const[103] = 0000000000000001
(3370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3370)               Read Const[26] = 0000000000000400
(3370)               Write alu.WR2 = 0000000000064d93
(3370)               Write cu.Cnt = 26c
(3370)               Write PHYSPG = 193
(3372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3372)               Read Const[1] = 0000000000000000
(3372)               Write UREG = 00064d93
(3372)               Write PageReprio[403] = 0
(3374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3374)               Read Const[103] = 0000000000000001
(3376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3376)               Read Const[103] = 0000000000000001
(3378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3378)               Read Const[26] = 0000000000000400
(3378)               Write alu.WR2 = 0000000000065194
(3378)               Write cu.Cnt = 26b
(3378)               Write PHYSPG = 194
(3380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3380)               Read Const[1] = 0000000000000000
(3380)               Write UREG = 00065194
(3380)               Write PageReprio[404] = 0
(3382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3382)               Read Const[103] = 0000000000000001
(3384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3384)               Read Const[103] = 0000000000000001
(3386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3386)               Read Const[26] = 0000000000000400
(3386)               Write alu.WR2 = 0000000000065595
(3386)               Write cu.Cnt = 26a
(3386)               Write PHYSPG = 195
(3388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3388)               Read Const[1] = 0000000000000000
(3388)               Write UREG = 00065595
(3388)               Write PageReprio[405] = 0
(3390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3390)               Read Const[103] = 0000000000000001
(3392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3392)               Read Const[103] = 0000000000000001
(3394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3394)               Read Const[26] = 0000000000000400
(3394)               Write alu.WR2 = 0000000000065996
(3394)               Write cu.Cnt = 269
(3394)               Write PHYSPG = 196
(3396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3396)               Read Const[1] = 0000000000000000
(3396)               Write UREG = 00065996
(3396)               Write PageReprio[406] = 0
(3398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3398)               Read Const[103] = 0000000000000001
(3400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3400)               Read Const[103] = 0000000000000001
(3402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3402)               Read Const[26] = 0000000000000400
(3402)               Write alu.WR2 = 0000000000065d97
(3402)               Write cu.Cnt = 268
(3402)               Write PHYSPG = 197
(3404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3404)               Read Const[1] = 0000000000000000
(3404)               Write UREG = 00065d97
(3404)               Write PageReprio[407] = 0
(3406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3406)               Read Const[103] = 0000000000000001
(3408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3408)               Read Const[103] = 0000000000000001
(3410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3410)               Read Const[26] = 0000000000000400
(3410)               Write alu.WR2 = 0000000000066198
(3410)               Write cu.Cnt = 267
(3410)               Write PHYSPG = 198
(3412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3412)               Read Const[1] = 0000000000000000
(3412)               Write UREG = 00066198
(3412)               Write PageReprio[408] = 0
(3414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3414)               Read Const[103] = 0000000000000001
(3416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3416)               Read Const[103] = 0000000000000001
(3418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3418)               Read Const[26] = 0000000000000400
(3418)               Write alu.WR2 = 0000000000066599
(3418)               Write cu.Cnt = 266
(3418)               Write PHYSPG = 199
(3420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3420)               Read Const[1] = 0000000000000000
(3420)               Write UREG = 00066599
(3420)               Write PageReprio[409] = 0
(3422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3422)               Read Const[103] = 0000000000000001
(3424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3424)               Read Const[103] = 0000000000000001
(3426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3426)               Read Const[26] = 0000000000000400
(3426)               Write alu.WR2 = 000000000006699a
(3426)               Write cu.Cnt = 265
(3426)               Write PHYSPG = 19a
(3428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3428)               Read Const[1] = 0000000000000000
(3428)               Write UREG = 0006699a
(3428)               Write PageReprio[410] = 0
(3430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3430)               Read Const[103] = 0000000000000001
(3432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3432)               Read Const[103] = 0000000000000001
(3434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3434)               Read Const[26] = 0000000000000400
(3434)               Write alu.WR2 = 0000000000066d9b
(3434)               Write cu.Cnt = 264
(3434)               Write PHYSPG = 19b
(3436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3436)               Read Const[1] = 0000000000000000
(3436)               Write UREG = 00066d9b
(3436)               Write PageReprio[411] = 0
(3438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3438)               Read Const[103] = 0000000000000001
(3440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3440)               Read Const[103] = 0000000000000001
(3442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3442)               Read Const[26] = 0000000000000400
(3442)               Write alu.WR2 = 000000000006719c
(3442)               Write cu.Cnt = 263
(3442)               Write PHYSPG = 19c
(3444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3444)               Read Const[1] = 0000000000000000
(3444)               Write UREG = 0006719c
(3444)               Write PageReprio[412] = 0
(3446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3446)               Read Const[103] = 0000000000000001
(3448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3448)               Read Const[103] = 0000000000000001
(3450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3450)               Read Const[26] = 0000000000000400
(3450)               Write alu.WR2 = 000000000006759d
(3450)               Write cu.Cnt = 262
(3450)               Write PHYSPG = 19d
(3452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3452)               Read Const[1] = 0000000000000000
(3452)               Write UREG = 0006759d
(3452)               Write PageReprio[413] = 0
(3454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3454)               Read Const[103] = 0000000000000001
(3456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3456)               Read Const[103] = 0000000000000001
(3458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3458)               Read Const[26] = 0000000000000400
(3458)               Write alu.WR2 = 000000000006799e
(3458)               Write cu.Cnt = 261
(3458)               Write PHYSPG = 19e
(3460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3460)               Read Const[1] = 0000000000000000
(3460)               Write UREG = 0006799e
(3460)               Write PageReprio[414] = 0
(3462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3462)               Read Const[103] = 0000000000000001
(3464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3464)               Read Const[103] = 0000000000000001
(3466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3466)               Read Const[26] = 0000000000000400
(3466)               Write alu.WR2 = 0000000000067d9f
(3466)               Write cu.Cnt = 260
(3466)               Write PHYSPG = 19f
(3468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3468)               Read Const[1] = 0000000000000000
(3468)               Write UREG = 00067d9f
(3468)               Write PageReprio[415] = 0
(3470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3470)               Read Const[103] = 0000000000000001
(3472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3472)               Read Const[103] = 0000000000000001
(3474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3474)               Read Const[26] = 0000000000000400
(3474)               Write alu.WR2 = 00000000000681a0
(3474)               Write cu.Cnt = 25f
(3474)               Write PHYSPG = 1a0
(3476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3476)               Read Const[1] = 0000000000000000
(3476)               Write UREG = 000681a0
(3476)               Write PageReprio[416] = 0
(3478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3478)               Read Const[103] = 0000000000000001
(3480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3480)               Read Const[103] = 0000000000000001
(3482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3482)               Read Const[26] = 0000000000000400
(3482)               Write alu.WR2 = 00000000000685a1
(3482)               Write cu.Cnt = 25e
(3482)               Write PHYSPG = 1a1
(3484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3484)               Read Const[1] = 0000000000000000
(3484)               Write UREG = 000685a1
(3484)               Write PageReprio[417] = 0
(3486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3486)               Read Const[103] = 0000000000000001
(3488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3488)               Read Const[103] = 0000000000000001
(3490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3490)               Read Const[26] = 0000000000000400
(3490)               Write alu.WR2 = 00000000000689a2
(3490)               Write cu.Cnt = 25d
(3490)               Write PHYSPG = 1a2
(3492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3492)               Read Const[1] = 0000000000000000
(3492)               Write UREG = 000689a2
(3492)               Write PageReprio[418] = 0
(3494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3494)               Read Const[103] = 0000000000000001
(3496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3496)               Read Const[103] = 0000000000000001
(3498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3498)               Read Const[26] = 0000000000000400
(3498)               Write alu.WR2 = 0000000000068da3
(3498)               Write cu.Cnt = 25c
(3498)               Write PHYSPG = 1a3
(3500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3500)               Read Const[1] = 0000000000000000
(3500)               Write UREG = 00068da3
(3500)               Write PageReprio[419] = 0
(3502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3502)               Read Const[103] = 0000000000000001
(3504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3504)               Read Const[103] = 0000000000000001
(3506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3506)               Read Const[26] = 0000000000000400
(3506)               Write alu.WR2 = 00000000000691a4
(3506)               Write cu.Cnt = 25b
(3506)               Write PHYSPG = 1a4
(3508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3508)               Read Const[1] = 0000000000000000
(3508)               Write UREG = 000691a4
(3508)               Write PageReprio[420] = 0
(3510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3510)               Read Const[103] = 0000000000000001
(3512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3512)               Read Const[103] = 0000000000000001
(3514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3514)               Read Const[26] = 0000000000000400
(3514)               Write alu.WR2 = 00000000000695a5
(3514)               Write cu.Cnt = 25a
(3514)               Write PHYSPG = 1a5
(3516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3516)               Read Const[1] = 0000000000000000
(3516)               Write UREG = 000695a5
(3516)               Write PageReprio[421] = 0
(3518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3518)               Read Const[103] = 0000000000000001
(3520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3520)               Read Const[103] = 0000000000000001
(3522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3522)               Read Const[26] = 0000000000000400
(3522)               Write alu.WR2 = 00000000000699a6
(3522)               Write cu.Cnt = 259
(3522)               Write PHYSPG = 1a6
(3524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3524)               Read Const[1] = 0000000000000000
(3524)               Write UREG = 000699a6
(3524)               Write PageReprio[422] = 0
(3526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3526)               Read Const[103] = 0000000000000001
(3528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3528)               Read Const[103] = 0000000000000001
(3530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3530)               Read Const[26] = 0000000000000400
(3530)               Write alu.WR2 = 0000000000069da7
(3530)               Write cu.Cnt = 258
(3530)               Write PHYSPG = 1a7
(3532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3532)               Read Const[1] = 0000000000000000
(3532)               Write UREG = 00069da7
(3532)               Write PageReprio[423] = 0
(3534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3534)               Read Const[103] = 0000000000000001
(3536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3536)               Read Const[103] = 0000000000000001
(3538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3538)               Read Const[26] = 0000000000000400
(3538)               Write alu.WR2 = 000000000006a1a8
(3538)               Write cu.Cnt = 257
(3538)               Write PHYSPG = 1a8
(3540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3540)               Read Const[1] = 0000000000000000
(3540)               Write UREG = 0006a1a8
(3540)               Write PageReprio[424] = 0
(3542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3542)               Read Const[103] = 0000000000000001
(3544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3544)               Read Const[103] = 0000000000000001
(3546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3546)               Read Const[26] = 0000000000000400
(3546)               Write alu.WR2 = 000000000006a5a9
(3546)               Write cu.Cnt = 256
(3546)               Write PHYSPG = 1a9
(3548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3548)               Read Const[1] = 0000000000000000
(3548)               Write UREG = 0006a5a9
(3548)               Write PageReprio[425] = 0
(3550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3550)               Read Const[103] = 0000000000000001
(3552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3552)               Read Const[103] = 0000000000000001
(3554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3554)               Read Const[26] = 0000000000000400
(3554)               Write alu.WR2 = 000000000006a9aa
(3554)               Write cu.Cnt = 255
(3554)               Write PHYSPG = 1aa
(3556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3556)               Read Const[1] = 0000000000000000
(3556)               Write UREG = 0006a9aa
(3556)               Write PageReprio[426] = 0
(3558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3558)               Read Const[103] = 0000000000000001
(3560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3560)               Read Const[103] = 0000000000000001
(3562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3562)               Read Const[26] = 0000000000000400
(3562)               Write alu.WR2 = 000000000006adab
(3562)               Write cu.Cnt = 254
(3562)               Write PHYSPG = 1ab
(3564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3564)               Read Const[1] = 0000000000000000
(3564)               Write UREG = 0006adab
(3564)               Write PageReprio[427] = 0
(3566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3566)               Read Const[103] = 0000000000000001
(3568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3568)               Read Const[103] = 0000000000000001
(3570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3570)               Read Const[26] = 0000000000000400
(3570)               Write alu.WR2 = 000000000006b1ac
(3570)               Write cu.Cnt = 253
(3570)               Write PHYSPG = 1ac
(3572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3572)               Read Const[1] = 0000000000000000
(3572)               Write UREG = 0006b1ac
(3572)               Write PageReprio[428] = 0
(3574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3574)               Read Const[103] = 0000000000000001
(3576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3576)               Read Const[103] = 0000000000000001
(3578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3578)               Read Const[26] = 0000000000000400
(3578)               Write alu.WR2 = 000000000006b5ad
(3578)               Write cu.Cnt = 252
(3578)               Write PHYSPG = 1ad
(3580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3580)               Read Const[1] = 0000000000000000
(3580)               Write UREG = 0006b5ad
(3580)               Write PageReprio[429] = 0
(3582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3582)               Read Const[103] = 0000000000000001
(3584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3584)               Read Const[103] = 0000000000000001
(3586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3586)               Read Const[26] = 0000000000000400
(3586)               Write alu.WR2 = 000000000006b9ae
(3586)               Write cu.Cnt = 251
(3586)               Write PHYSPG = 1ae
(3588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3588)               Read Const[1] = 0000000000000000
(3588)               Write UREG = 0006b9ae
(3588)               Write PageReprio[430] = 0
(3590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3590)               Read Const[103] = 0000000000000001
(3592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3592)               Read Const[103] = 0000000000000001
(3594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3594)               Read Const[26] = 0000000000000400
(3594)               Write alu.WR2 = 000000000006bdaf
(3594)               Write cu.Cnt = 250
(3594)               Write PHYSPG = 1af
(3596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3596)               Read Const[1] = 0000000000000000
(3596)               Write UREG = 0006bdaf
(3596)               Write PageReprio[431] = 0
(3598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3598)               Read Const[103] = 0000000000000001
(3600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3600)               Read Const[103] = 0000000000000001
(3602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3602)               Read Const[26] = 0000000000000400
(3602)               Write alu.WR2 = 000000000006c1b0
(3602)               Write cu.Cnt = 24f
(3602)               Write PHYSPG = 1b0
(3604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3604)               Read Const[1] = 0000000000000000
(3604)               Write UREG = 0006c1b0
(3604)               Write PageReprio[432] = 0
(3606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3606)               Read Const[103] = 0000000000000001
(3608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3608)               Read Const[103] = 0000000000000001
(3610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3610)               Read Const[26] = 0000000000000400
(3610)               Write alu.WR2 = 000000000006c5b1
(3610)               Write cu.Cnt = 24e
(3610)               Write PHYSPG = 1b1
(3612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3612)               Read Const[1] = 0000000000000000
(3612)               Write UREG = 0006c5b1
(3612)               Write PageReprio[433] = 0
(3614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3614)               Read Const[103] = 0000000000000001
(3616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3616)               Read Const[103] = 0000000000000001
(3618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3618)               Read Const[26] = 0000000000000400
(3618)               Write alu.WR2 = 000000000006c9b2
(3618)               Write cu.Cnt = 24d
(3618)               Write PHYSPG = 1b2
(3620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3620)               Read Const[1] = 0000000000000000
(3620)               Write UREG = 0006c9b2
(3620)               Write PageReprio[434] = 0
(3622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3622)               Read Const[103] = 0000000000000001
(3624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3624)               Read Const[103] = 0000000000000001
(3626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3626)               Read Const[26] = 0000000000000400
(3626)               Write alu.WR2 = 000000000006cdb3
(3626)               Write cu.Cnt = 24c
(3626)               Write PHYSPG = 1b3
(3628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3628)               Read Const[1] = 0000000000000000
(3628)               Write UREG = 0006cdb3
(3628)               Write PageReprio[435] = 0
(3630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3630)               Read Const[103] = 0000000000000001
(3632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3632)               Read Const[103] = 0000000000000001
(3634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3634)               Read Const[26] = 0000000000000400
(3634)               Write alu.WR2 = 000000000006d1b4
(3634)               Write cu.Cnt = 24b
(3634)               Write PHYSPG = 1b4
(3636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3636)               Read Const[1] = 0000000000000000
(3636)               Write UREG = 0006d1b4
(3636)               Write PageReprio[436] = 0
(3638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3638)               Read Const[103] = 0000000000000001
(3640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3640)               Read Const[103] = 0000000000000001
(3642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3642)               Read Const[26] = 0000000000000400
(3642)               Write alu.WR2 = 000000000006d5b5
(3642)               Write cu.Cnt = 24a
(3642)               Write PHYSPG = 1b5
(3644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3644)               Read Const[1] = 0000000000000000
(3644)               Write UREG = 0006d5b5
(3644)               Write PageReprio[437] = 0
(3646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3646)               Read Const[103] = 0000000000000001
(3648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3648)               Read Const[103] = 0000000000000001
(3650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3650)               Read Const[26] = 0000000000000400
(3650)               Write alu.WR2 = 000000000006d9b6
(3650)               Write cu.Cnt = 249
(3650)               Write PHYSPG = 1b6
(3652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3652)               Read Const[1] = 0000000000000000
(3652)               Write UREG = 0006d9b6
(3652)               Write PageReprio[438] = 0
(3654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3654)               Read Const[103] = 0000000000000001
(3656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3656)               Read Const[103] = 0000000000000001
(3658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3658)               Read Const[26] = 0000000000000400
(3658)               Write alu.WR2 = 000000000006ddb7
(3658)               Write cu.Cnt = 248
(3658)               Write PHYSPG = 1b7
(3660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3660)               Read Const[1] = 0000000000000000
(3660)               Write UREG = 0006ddb7
(3660)               Write PageReprio[439] = 0
(3662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3662)               Read Const[103] = 0000000000000001
(3664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3664)               Read Const[103] = 0000000000000001
(3666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3666)               Read Const[26] = 0000000000000400
(3666)               Write alu.WR2 = 000000000006e1b8
(3666)               Write cu.Cnt = 247
(3666)               Write PHYSPG = 1b8
(3668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3668)               Read Const[1] = 0000000000000000
(3668)               Write UREG = 0006e1b8
(3668)               Write PageReprio[440] = 0
(3670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3670)               Read Const[103] = 0000000000000001
(3672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3672)               Read Const[103] = 0000000000000001
(3674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3674)               Read Const[26] = 0000000000000400
(3674)               Write alu.WR2 = 000000000006e5b9
(3674)               Write cu.Cnt = 246
(3674)               Write PHYSPG = 1b9
(3676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3676)               Read Const[1] = 0000000000000000
(3676)               Write UREG = 0006e5b9
(3676)               Write PageReprio[441] = 0
(3678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3678)               Read Const[103] = 0000000000000001
(3680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3680)               Read Const[103] = 0000000000000001
(3682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3682)               Read Const[26] = 0000000000000400
(3682)               Write alu.WR2 = 000000000006e9ba
(3682)               Write cu.Cnt = 245
(3682)               Write PHYSPG = 1ba
(3684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3684)               Read Const[1] = 0000000000000000
(3684)               Write UREG = 0006e9ba
(3684)               Write PageReprio[442] = 0
(3686) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3686)               Read Const[103] = 0000000000000001
(3688) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3688)               Read Const[103] = 0000000000000001
(3690) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3690)               Read Const[26] = 0000000000000400
(3690)               Write alu.WR2 = 000000000006edbb
(3690)               Write cu.Cnt = 244
(3690)               Write PHYSPG = 1bb
(3692) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3692)               Read Const[1] = 0000000000000000
(3692)               Write UREG = 0006edbb
(3692)               Write PageReprio[443] = 0
(3694) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3694)               Read Const[103] = 0000000000000001
(3696) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3696)               Read Const[103] = 0000000000000001
(3698) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3698)               Read Const[26] = 0000000000000400
(3698)               Write alu.WR2 = 000000000006f1bc
(3698)               Write cu.Cnt = 243
(3698)               Write PHYSPG = 1bc
(3700) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3700)               Read Const[1] = 0000000000000000
(3700)               Write UREG = 0006f1bc
(3700)               Write PageReprio[444] = 0
(3702) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3702)               Read Const[103] = 0000000000000001
(3704) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3704)               Read Const[103] = 0000000000000001
(3706) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3706)               Read Const[26] = 0000000000000400
(3706)               Write alu.WR2 = 000000000006f5bd
(3706)               Write cu.Cnt = 242
(3706)               Write PHYSPG = 1bd
(3708) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3708)               Read Const[1] = 0000000000000000
(3708)               Write UREG = 0006f5bd
(3708)               Write PageReprio[445] = 0
(3710) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3710)               Read Const[103] = 0000000000000001
(3712) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3712)               Read Const[103] = 0000000000000001
(3714) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3714)               Read Const[26] = 0000000000000400
(3714)               Write alu.WR2 = 000000000006f9be
(3714)               Write cu.Cnt = 241
(3714)               Write PHYSPG = 1be
(3716) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3716)               Read Const[1] = 0000000000000000
(3716)               Write UREG = 0006f9be
(3716)               Write PageReprio[446] = 0
(3718) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3718)               Read Const[103] = 0000000000000001
(3720) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3720)               Read Const[103] = 0000000000000001
(3722) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3722)               Read Const[26] = 0000000000000400
(3722)               Write alu.WR2 = 000000000006fdbf
(3722)               Write cu.Cnt = 240
(3722)               Write PHYSPG = 1bf
(3724) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3724)               Read Const[1] = 0000000000000000
(3724)               Write UREG = 0006fdbf
(3724)               Write PageReprio[447] = 0
(3726) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3726)               Read Const[103] = 0000000000000001
(3728) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3728)               Read Const[103] = 0000000000000001
(3730) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3730)               Read Const[26] = 0000000000000400
(3730)               Write alu.WR2 = 00000000000701c0
(3730)               Write cu.Cnt = 23f
(3730)               Write PHYSPG = 1c0
(3732) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3732)               Read Const[1] = 0000000000000000
(3732)               Write UREG = 000701c0
(3732)               Write PageReprio[448] = 0
(3734) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3734)               Read Const[103] = 0000000000000001
(3736) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3736)               Read Const[103] = 0000000000000001
(3738) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3738)               Read Const[26] = 0000000000000400
(3738)               Write alu.WR2 = 00000000000705c1
(3738)               Write cu.Cnt = 23e
(3738)               Write PHYSPG = 1c1
(3740) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3740)               Read Const[1] = 0000000000000000
(3740)               Write UREG = 000705c1
(3740)               Write PageReprio[449] = 0
(3742) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3742)               Read Const[103] = 0000000000000001
(3744) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3744)               Read Const[103] = 0000000000000001
(3746) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3746)               Read Const[26] = 0000000000000400
(3746)               Write alu.WR2 = 00000000000709c2
(3746)               Write cu.Cnt = 23d
(3746)               Write PHYSPG = 1c2
(3748) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3748)               Read Const[1] = 0000000000000000
(3748)               Write UREG = 000709c2
(3748)               Write PageReprio[450] = 0
(3750) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3750)               Read Const[103] = 0000000000000001
(3752) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3752)               Read Const[103] = 0000000000000001
(3754) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3754)               Read Const[26] = 0000000000000400
(3754)               Write alu.WR2 = 0000000000070dc3
(3754)               Write cu.Cnt = 23c
(3754)               Write PHYSPG = 1c3
(3756) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3756)               Read Const[1] = 0000000000000000
(3756)               Write UREG = 00070dc3
(3756)               Write PageReprio[451] = 0
(3758) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3758)               Read Const[103] = 0000000000000001
(3760) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3760)               Read Const[103] = 0000000000000001
(3762) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3762)               Read Const[26] = 0000000000000400
(3762)               Write alu.WR2 = 00000000000711c4
(3762)               Write cu.Cnt = 23b
(3762)               Write PHYSPG = 1c4
(3764) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3764)               Read Const[1] = 0000000000000000
(3764)               Write UREG = 000711c4
(3764)               Write PageReprio[452] = 0
(3766) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3766)               Read Const[103] = 0000000000000001
(3768) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3768)               Read Const[103] = 0000000000000001
(3770) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3770)               Read Const[26] = 0000000000000400
(3770)               Write alu.WR2 = 00000000000715c5
(3770)               Write cu.Cnt = 23a
(3770)               Write PHYSPG = 1c5
(3772) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3772)               Read Const[1] = 0000000000000000
(3772)               Write UREG = 000715c5
(3772)               Write PageReprio[453] = 0
(3774) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3774)               Read Const[103] = 0000000000000001
(3776) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3776)               Read Const[103] = 0000000000000001
(3778) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3778)               Read Const[26] = 0000000000000400
(3778)               Write alu.WR2 = 00000000000719c6
(3778)               Write cu.Cnt = 239
(3778)               Write PHYSPG = 1c6
(3780) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3780)               Read Const[1] = 0000000000000000
(3780)               Write UREG = 000719c6
(3780)               Write PageReprio[454] = 0
(3782) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3782)               Read Const[103] = 0000000000000001
(3784) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3784)               Read Const[103] = 0000000000000001
(3786) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3786)               Read Const[26] = 0000000000000400
(3786)               Write alu.WR2 = 0000000000071dc7
(3786)               Write cu.Cnt = 238
(3786)               Write PHYSPG = 1c7
(3788) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3788)               Read Const[1] = 0000000000000000
(3788)               Write UREG = 00071dc7
(3788)               Write PageReprio[455] = 0
(3790) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3790)               Read Const[103] = 0000000000000001
(3792) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3792)               Read Const[103] = 0000000000000001
(3794) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3794)               Read Const[26] = 0000000000000400
(3794)               Write alu.WR2 = 00000000000721c8
(3794)               Write cu.Cnt = 237
(3794)               Write PHYSPG = 1c8
(3796) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3796)               Read Const[1] = 0000000000000000
(3796)               Write UREG = 000721c8
(3796)               Write PageReprio[456] = 0
(3798) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3798)               Read Const[103] = 0000000000000001
(3800) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3800)               Read Const[103] = 0000000000000001
(3802) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3802)               Read Const[26] = 0000000000000400
(3802)               Write alu.WR2 = 00000000000725c9
(3802)               Write cu.Cnt = 236
(3802)               Write PHYSPG = 1c9
(3804) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3804)               Read Const[1] = 0000000000000000
(3804)               Write UREG = 000725c9
(3804)               Write PageReprio[457] = 0
(3806) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3806)               Read Const[103] = 0000000000000001
(3808) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3808)               Read Const[103] = 0000000000000001
(3810) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3810)               Read Const[26] = 0000000000000400
(3810)               Write alu.WR2 = 00000000000729ca
(3810)               Write cu.Cnt = 235
(3810)               Write PHYSPG = 1ca
(3812) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3812)               Read Const[1] = 0000000000000000
(3812)               Write UREG = 000729ca
(3812)               Write PageReprio[458] = 0
(3814) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3814)               Read Const[103] = 0000000000000001
(3816) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3816)               Read Const[103] = 0000000000000001
(3818) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3818)               Read Const[26] = 0000000000000400
(3818)               Write alu.WR2 = 0000000000072dcb
(3818)               Write cu.Cnt = 234
(3818)               Write PHYSPG = 1cb
(3820) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3820)               Read Const[1] = 0000000000000000
(3820)               Write UREG = 00072dcb
(3820)               Write PageReprio[459] = 0
(3822) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3822)               Read Const[103] = 0000000000000001
(3824) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3824)               Read Const[103] = 0000000000000001
(3826) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3826)               Read Const[26] = 0000000000000400
(3826)               Write alu.WR2 = 00000000000731cc
(3826)               Write cu.Cnt = 233
(3826)               Write PHYSPG = 1cc
(3828) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3828)               Read Const[1] = 0000000000000000
(3828)               Write UREG = 000731cc
(3828)               Write PageReprio[460] = 0
(3830) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3830)               Read Const[103] = 0000000000000001
(3832) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3832)               Read Const[103] = 0000000000000001
(3834) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3834)               Read Const[26] = 0000000000000400
(3834)               Write alu.WR2 = 00000000000735cd
(3834)               Write cu.Cnt = 232
(3834)               Write PHYSPG = 1cd
(3836) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3836)               Read Const[1] = 0000000000000000
(3836)               Write UREG = 000735cd
(3836)               Write PageReprio[461] = 0
(3838) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3838)               Read Const[103] = 0000000000000001
(3840) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3840)               Read Const[103] = 0000000000000001
(3842) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3842)               Read Const[26] = 0000000000000400
(3842)               Write alu.WR2 = 00000000000739ce
(3842)               Write cu.Cnt = 231
(3842)               Write PHYSPG = 1ce
(3844) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3844)               Read Const[1] = 0000000000000000
(3844)               Write UREG = 000739ce
(3844)               Write PageReprio[462] = 0
(3846) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3846)               Read Const[103] = 0000000000000001
(3848) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3848)               Read Const[103] = 0000000000000001
(3850) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3850)               Read Const[26] = 0000000000000400
(3850)               Write alu.WR2 = 0000000000073dcf
(3850)               Write cu.Cnt = 230
(3850)               Write PHYSPG = 1cf
(3852) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3852)               Read Const[1] = 0000000000000000
(3852)               Write UREG = 00073dcf
(3852)               Write PageReprio[463] = 0
(3854) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3854)               Read Const[103] = 0000000000000001
(3856) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3856)               Read Const[103] = 0000000000000001
(3858) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3858)               Read Const[26] = 0000000000000400
(3858)               Write alu.WR2 = 00000000000741d0
(3858)               Write cu.Cnt = 22f
(3858)               Write PHYSPG = 1d0
(3860) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3860)               Read Const[1] = 0000000000000000
(3860)               Write UREG = 000741d0
(3860)               Write PageReprio[464] = 0
(3862) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3862)               Read Const[103] = 0000000000000001
(3864) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3864)               Read Const[103] = 0000000000000001
(3866) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3866)               Read Const[26] = 0000000000000400
(3866)               Write alu.WR2 = 00000000000745d1
(3866)               Write cu.Cnt = 22e
(3866)               Write PHYSPG = 1d1
(3868) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3868)               Read Const[1] = 0000000000000000
(3868)               Write UREG = 000745d1
(3868)               Write PageReprio[465] = 0
(3870) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3870)               Read Const[103] = 0000000000000001
(3872) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3872)               Read Const[103] = 0000000000000001
(3874) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3874)               Read Const[26] = 0000000000000400
(3874)               Write alu.WR2 = 00000000000749d2
(3874)               Write cu.Cnt = 22d
(3874)               Write PHYSPG = 1d2
(3876) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3876)               Read Const[1] = 0000000000000000
(3876)               Write UREG = 000749d2
(3876)               Write PageReprio[466] = 0
(3878) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3878)               Read Const[103] = 0000000000000001
(3880) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3880)               Read Const[103] = 0000000000000001
(3882) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3882)               Read Const[26] = 0000000000000400
(3882)               Write alu.WR2 = 0000000000074dd3
(3882)               Write cu.Cnt = 22c
(3882)               Write PHYSPG = 1d3
(3884) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3884)               Read Const[1] = 0000000000000000
(3884)               Write UREG = 00074dd3
(3884)               Write PageReprio[467] = 0
(3886) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3886)               Read Const[103] = 0000000000000001
(3888) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3888)               Read Const[103] = 0000000000000001
(3890) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3890)               Read Const[26] = 0000000000000400
(3890)               Write alu.WR2 = 00000000000751d4
(3890)               Write cu.Cnt = 22b
(3890)               Write PHYSPG = 1d4
(3892) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3892)               Read Const[1] = 0000000000000000
(3892)               Write UREG = 000751d4
(3892)               Write PageReprio[468] = 0
(3894) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3894)               Read Const[103] = 0000000000000001
(3896) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3896)               Read Const[103] = 0000000000000001
(3898) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3898)               Read Const[26] = 0000000000000400
(3898)               Write alu.WR2 = 00000000000755d5
(3898)               Write cu.Cnt = 22a
(3898)               Write PHYSPG = 1d5
(3900) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3900)               Read Const[1] = 0000000000000000
(3900)               Write UREG = 000755d5
(3900)               Write PageReprio[469] = 0
(3902) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3902)               Read Const[103] = 0000000000000001
(3904) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3904)               Read Const[103] = 0000000000000001
(3906) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3906)               Read Const[26] = 0000000000000400
(3906)               Write alu.WR2 = 00000000000759d6
(3906)               Write cu.Cnt = 229
(3906)               Write PHYSPG = 1d6
(3908) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3908)               Read Const[1] = 0000000000000000
(3908)               Write UREG = 000759d6
(3908)               Write PageReprio[470] = 0
(3910) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3910)               Read Const[103] = 0000000000000001
(3912) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3912)               Read Const[103] = 0000000000000001
(3914) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3914)               Read Const[26] = 0000000000000400
(3914)               Write alu.WR2 = 0000000000075dd7
(3914)               Write cu.Cnt = 228
(3914)               Write PHYSPG = 1d7
(3916) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3916)               Read Const[1] = 0000000000000000
(3916)               Write UREG = 00075dd7
(3916)               Write PageReprio[471] = 0
(3918) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3918)               Read Const[103] = 0000000000000001
(3920) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3920)               Read Const[103] = 0000000000000001
(3922) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3922)               Read Const[26] = 0000000000000400
(3922)               Write alu.WR2 = 00000000000761d8
(3922)               Write cu.Cnt = 227
(3922)               Write PHYSPG = 1d8
(3924) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3924)               Read Const[1] = 0000000000000000
(3924)               Write UREG = 000761d8
(3924)               Write PageReprio[472] = 0
(3926) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3926)               Read Const[103] = 0000000000000001
(3928) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3928)               Read Const[103] = 0000000000000001
(3930) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3930)               Read Const[26] = 0000000000000400
(3930)               Write alu.WR2 = 00000000000765d9
(3930)               Write cu.Cnt = 226
(3930)               Write PHYSPG = 1d9
(3932) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3932)               Read Const[1] = 0000000000000000
(3932)               Write UREG = 000765d9
(3932)               Write PageReprio[473] = 0
(3934) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3934)               Read Const[103] = 0000000000000001
(3936) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3936)               Read Const[103] = 0000000000000001
(3938) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3938)               Read Const[26] = 0000000000000400
(3938)               Write alu.WR2 = 00000000000769da
(3938)               Write cu.Cnt = 225
(3938)               Write PHYSPG = 1da
(3940) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3940)               Read Const[1] = 0000000000000000
(3940)               Write UREG = 000769da
(3940)               Write PageReprio[474] = 0
(3942) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3942)               Read Const[103] = 0000000000000001
(3944) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3944)               Read Const[103] = 0000000000000001
(3946) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3946)               Read Const[26] = 0000000000000400
(3946)               Write alu.WR2 = 0000000000076ddb
(3946)               Write cu.Cnt = 224
(3946)               Write PHYSPG = 1db
(3948) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3948)               Read Const[1] = 0000000000000000
(3948)               Write UREG = 00076ddb
(3948)               Write PageReprio[475] = 0
(3950) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3950)               Read Const[103] = 0000000000000001
(3952) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3952)               Read Const[103] = 0000000000000001
(3954) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3954)               Read Const[26] = 0000000000000400
(3954)               Write alu.WR2 = 00000000000771dc
(3954)               Write cu.Cnt = 223
(3954)               Write PHYSPG = 1dc
(3956) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3956)               Read Const[1] = 0000000000000000
(3956)               Write UREG = 000771dc
(3956)               Write PageReprio[476] = 0
(3958) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3958)               Read Const[103] = 0000000000000001
(3960) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3960)               Read Const[103] = 0000000000000001
(3962) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3962)               Read Const[26] = 0000000000000400
(3962)               Write alu.WR2 = 00000000000775dd
(3962)               Write cu.Cnt = 222
(3962)               Write PHYSPG = 1dd
(3964) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3964)               Read Const[1] = 0000000000000000
(3964)               Write UREG = 000775dd
(3964)               Write PageReprio[477] = 0
(3966) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3966)               Read Const[103] = 0000000000000001
(3968) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3968)               Read Const[103] = 0000000000000001
(3970) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3970)               Read Const[26] = 0000000000000400
(3970)               Write alu.WR2 = 00000000000779de
(3970)               Write cu.Cnt = 221
(3970)               Write PHYSPG = 1de
(3972) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3972)               Read Const[1] = 0000000000000000
(3972)               Write UREG = 000779de
(3972)               Write PageReprio[478] = 0
(3974) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3974)               Read Const[103] = 0000000000000001
(3976) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3976)               Read Const[103] = 0000000000000001
(3978) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3978)               Read Const[26] = 0000000000000400
(3978)               Write alu.WR2 = 0000000000077ddf
(3978)               Write cu.Cnt = 220
(3978)               Write PHYSPG = 1df
(3980) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3980)               Read Const[1] = 0000000000000000
(3980)               Write UREG = 00077ddf
(3980)               Write PageReprio[479] = 0
(3982) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3982)               Read Const[103] = 0000000000000001
(3984) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3984)               Read Const[103] = 0000000000000001
(3986) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3986)               Read Const[26] = 0000000000000400
(3986)               Write alu.WR2 = 00000000000781e0
(3986)               Write cu.Cnt = 21f
(3986)               Write PHYSPG = 1e0
(3988) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3988)               Read Const[1] = 0000000000000000
(3988)               Write UREG = 000781e0
(3988)               Write PageReprio[480] = 0
(3990) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3990)               Read Const[103] = 0000000000000001
(3992) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(3992)               Read Const[103] = 0000000000000001
(3994) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(3994)               Read Const[26] = 0000000000000400
(3994)               Write alu.WR2 = 00000000000785e1
(3994)               Write cu.Cnt = 21e
(3994)               Write PHYSPG = 1e1
(3996) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(3996)               Read Const[1] = 0000000000000000
(3996)               Write UREG = 000785e1
(3996)               Write PageReprio[481] = 0
(3998) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(3998)               Read Const[103] = 0000000000000001
(4000) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4000)               Read Const[103] = 0000000000000001
(4002) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4002)               Read Const[26] = 0000000000000400
(4002)               Write alu.WR2 = 00000000000789e2
(4002)               Write cu.Cnt = 21d
(4002)               Write PHYSPG = 1e2
(4004) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4004)               Read Const[1] = 0000000000000000
(4004)               Write UREG = 000789e2
(4004)               Write PageReprio[482] = 0
(4006) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4006)               Read Const[103] = 0000000000000001
(4008) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4008)               Read Const[103] = 0000000000000001
(4010) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4010)               Read Const[26] = 0000000000000400
(4010)               Write alu.WR2 = 0000000000078de3
(4010)               Write cu.Cnt = 21c
(4010)               Write PHYSPG = 1e3
(4012) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4012)               Read Const[1] = 0000000000000000
(4012)               Write UREG = 00078de3
(4012)               Write PageReprio[483] = 0
(4014) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4014)               Read Const[103] = 0000000000000001
(4016) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4016)               Read Const[103] = 0000000000000001
(4018) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4018)               Read Const[26] = 0000000000000400
(4018)               Write alu.WR2 = 00000000000791e4
(4018)               Write cu.Cnt = 21b
(4018)               Write PHYSPG = 1e4
(4020) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4020)               Read Const[1] = 0000000000000000
(4020)               Write UREG = 000791e4
(4020)               Write PageReprio[484] = 0
(4022) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4022)               Read Const[103] = 0000000000000001
(4024) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4024)               Read Const[103] = 0000000000000001
(4026) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4026)               Read Const[26] = 0000000000000400
(4026)               Write alu.WR2 = 00000000000795e5
(4026)               Write cu.Cnt = 21a
(4026)               Write PHYSPG = 1e5
(4028) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4028)               Read Const[1] = 0000000000000000
(4028)               Write UREG = 000795e5
(4028)               Write PageReprio[485] = 0
(4030) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4030)               Read Const[103] = 0000000000000001
(4032) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4032)               Read Const[103] = 0000000000000001
(4034) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4034)               Read Const[26] = 0000000000000400
(4034)               Write alu.WR2 = 00000000000799e6
(4034)               Write cu.Cnt = 219
(4034)               Write PHYSPG = 1e6
(4036) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4036)               Read Const[1] = 0000000000000000
(4036)               Write UREG = 000799e6
(4036)               Write PageReprio[486] = 0
(4038) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4038)               Read Const[103] = 0000000000000001
(4040) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4040)               Read Const[103] = 0000000000000001
(4042) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4042)               Read Const[26] = 0000000000000400
(4042)               Write alu.WR2 = 0000000000079de7
(4042)               Write cu.Cnt = 218
(4042)               Write PHYSPG = 1e7
(4044) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4044)               Read Const[1] = 0000000000000000
(4044)               Write UREG = 00079de7
(4044)               Write PageReprio[487] = 0
(4046) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4046)               Read Const[103] = 0000000000000001
(4048) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4048)               Read Const[103] = 0000000000000001
(4050) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4050)               Read Const[26] = 0000000000000400
(4050)               Write alu.WR2 = 000000000007a1e8
(4050)               Write cu.Cnt = 217
(4050)               Write PHYSPG = 1e8
(4052) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4052)               Read Const[1] = 0000000000000000
(4052)               Write UREG = 0007a1e8
(4052)               Write PageReprio[488] = 0
(4054) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4054)               Read Const[103] = 0000000000000001
(4056) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4056)               Read Const[103] = 0000000000000001
(4058) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4058)               Read Const[26] = 0000000000000400
(4058)               Write alu.WR2 = 000000000007a5e9
(4058)               Write cu.Cnt = 216
(4058)               Write PHYSPG = 1e9
(4060) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4060)               Read Const[1] = 0000000000000000
(4060)               Write UREG = 0007a5e9
(4060)               Write PageReprio[489] = 0
(4062) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4062)               Read Const[103] = 0000000000000001
(4064) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4064)               Read Const[103] = 0000000000000001
(4066) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4066)               Read Const[26] = 0000000000000400
(4066)               Write alu.WR2 = 000000000007a9ea
(4066)               Write cu.Cnt = 215
(4066)               Write PHYSPG = 1ea
(4068) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4068)               Read Const[1] = 0000000000000000
(4068)               Write UREG = 0007a9ea
(4068)               Write PageReprio[490] = 0
(4070) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4070)               Read Const[103] = 0000000000000001
(4072) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4072)               Read Const[103] = 0000000000000001
(4074) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4074)               Read Const[26] = 0000000000000400
(4074)               Write alu.WR2 = 000000000007adeb
(4074)               Write cu.Cnt = 214
(4074)               Write PHYSPG = 1eb
(4076) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4076)               Read Const[1] = 0000000000000000
(4076)               Write UREG = 0007adeb
(4076)               Write PageReprio[491] = 0
(4078) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4078)               Read Const[103] = 0000000000000001
(4080) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4080)               Read Const[103] = 0000000000000001
(4082) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4082)               Read Const[26] = 0000000000000400
(4082)               Write alu.WR2 = 000000000007b1ec
(4082)               Write cu.Cnt = 213
(4082)               Write PHYSPG = 1ec
(4084) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4084)               Read Const[1] = 0000000000000000
(4084)               Write UREG = 0007b1ec
(4084)               Write PageReprio[492] = 0
(4086) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4086)               Read Const[103] = 0000000000000001
(4088) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4088)               Read Const[103] = 0000000000000001
(4090) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4090)               Read Const[26] = 0000000000000400
(4090)               Write alu.WR2 = 000000000007b5ed
(4090)               Write cu.Cnt = 212
(4090)               Write PHYSPG = 1ed
(4092) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4092)               Read Const[1] = 0000000000000000
(4092)               Write UREG = 0007b5ed
(4092)               Write PageReprio[493] = 0
(4094) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4094)               Read Const[103] = 0000000000000001
(4096) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4096)               Read Const[103] = 0000000000000001
(4098) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4098)               Read Const[26] = 0000000000000400
(4098)               Write alu.WR2 = 000000000007b9ee
(4098)               Write cu.Cnt = 211
(4098)               Write PHYSPG = 1ee
(4100) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4100)               Read Const[1] = 0000000000000000
(4100)               Write UREG = 0007b9ee
(4100)               Write PageReprio[494] = 0
(4102) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4102)               Read Const[103] = 0000000000000001
(4104) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4104)               Read Const[103] = 0000000000000001
(4106) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4106)               Read Const[26] = 0000000000000400
(4106)               Write alu.WR2 = 000000000007bdef
(4106)               Write cu.Cnt = 210
(4106)               Write PHYSPG = 1ef
(4108) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4108)               Read Const[1] = 0000000000000000
(4108)               Write UREG = 0007bdef
(4108)               Write PageReprio[495] = 0
(4110) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4110)               Read Const[103] = 0000000000000001
(4112) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4112)               Read Const[103] = 0000000000000001
(4114) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4114)               Read Const[26] = 0000000000000400
(4114)               Write alu.WR2 = 000000000007c1f0
(4114)               Write cu.Cnt = 20f
(4114)               Write PHYSPG = 1f0
(4116) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4116)               Read Const[1] = 0000000000000000
(4116)               Write UREG = 0007c1f0
(4116)               Write PageReprio[496] = 0
(4118) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4118)               Read Const[103] = 0000000000000001
(4120) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4120)               Read Const[103] = 0000000000000001
(4122) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4122)               Read Const[26] = 0000000000000400
(4122)               Write alu.WR2 = 000000000007c5f1
(4122)               Write cu.Cnt = 20e
(4122)               Write PHYSPG = 1f1
(4124) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4124)               Read Const[1] = 0000000000000000
(4124)               Write UREG = 0007c5f1
(4124)               Write PageReprio[497] = 0
(4126) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4126)               Read Const[103] = 0000000000000001
(4128) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4128)               Read Const[103] = 0000000000000001
(4130) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4130)               Read Const[26] = 0000000000000400
(4130)               Write alu.WR2 = 000000000007c9f2
(4130)               Write cu.Cnt = 20d
(4130)               Write PHYSPG = 1f2
(4132) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4132)               Read Const[1] = 0000000000000000
(4132)               Write UREG = 0007c9f2
(4132)               Write PageReprio[498] = 0
(4134) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4134)               Read Const[103] = 0000000000000001
(4136) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4136)               Read Const[103] = 0000000000000001
(4138) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4138)               Read Const[26] = 0000000000000400
(4138)               Write alu.WR2 = 000000000007cdf3
(4138)               Write cu.Cnt = 20c
(4138)               Write PHYSPG = 1f3
(4140) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4140)               Read Const[1] = 0000000000000000
(4140)               Write UREG = 0007cdf3
(4140)               Write PageReprio[499] = 0
(4142) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4142)               Read Const[103] = 0000000000000001
(4144) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4144)               Read Const[103] = 0000000000000001
(4146) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4146)               Read Const[26] = 0000000000000400
(4146)               Write alu.WR2 = 000000000007d1f4
(4146)               Write cu.Cnt = 20b
(4146)               Write PHYSPG = 1f4
(4148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4148)               Read Const[1] = 0000000000000000
(4148)               Write UREG = 0007d1f4
(4148)               Write PageReprio[500] = 0
(4150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4150)               Read Const[103] = 0000000000000001
(4152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4152)               Read Const[103] = 0000000000000001
(4154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4154)               Read Const[26] = 0000000000000400
(4154)               Write alu.WR2 = 000000000007d5f5
(4154)               Write cu.Cnt = 20a
(4154)               Write PHYSPG = 1f5
(4156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4156)               Read Const[1] = 0000000000000000
(4156)               Write UREG = 0007d5f5
(4156)               Write PageReprio[501] = 0
(4158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4158)               Read Const[103] = 0000000000000001
(4160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4160)               Read Const[103] = 0000000000000001
(4162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4162)               Read Const[26] = 0000000000000400
(4162)               Write alu.WR2 = 000000000007d9f6
(4162)               Write cu.Cnt = 209
(4162)               Write PHYSPG = 1f6
(4164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4164)               Read Const[1] = 0000000000000000
(4164)               Write UREG = 0007d9f6
(4164)               Write PageReprio[502] = 0
(4166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4166)               Read Const[103] = 0000000000000001
(4168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4168)               Read Const[103] = 0000000000000001
(4170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4170)               Read Const[26] = 0000000000000400
(4170)               Write alu.WR2 = 000000000007ddf7
(4170)               Write cu.Cnt = 208
(4170)               Write PHYSPG = 1f7
(4172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4172)               Read Const[1] = 0000000000000000
(4172)               Write UREG = 0007ddf7
(4172)               Write PageReprio[503] = 0
(4174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4174)               Read Const[103] = 0000000000000001
(4176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4176)               Read Const[103] = 0000000000000001
(4178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4178)               Read Const[26] = 0000000000000400
(4178)               Write alu.WR2 = 000000000007e1f8
(4178)               Write cu.Cnt = 207
(4178)               Write PHYSPG = 1f8
(4180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4180)               Read Const[1] = 0000000000000000
(4180)               Write UREG = 0007e1f8
(4180)               Write PageReprio[504] = 0
(4182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4182)               Read Const[103] = 0000000000000001
(4184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4184)               Read Const[103] = 0000000000000001
(4186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4186)               Read Const[26] = 0000000000000400
(4186)               Write alu.WR2 = 000000000007e5f9
(4186)               Write cu.Cnt = 206
(4186)               Write PHYSPG = 1f9
(4188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4188)               Read Const[1] = 0000000000000000
(4188)               Write UREG = 0007e5f9
(4188)               Write PageReprio[505] = 0
(4190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4190)               Read Const[103] = 0000000000000001
(4192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4192)               Read Const[103] = 0000000000000001
(4194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4194)               Read Const[26] = 0000000000000400
(4194)               Write alu.WR2 = 000000000007e9fa
(4194)               Write cu.Cnt = 205
(4194)               Write PHYSPG = 1fa
(4196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4196)               Read Const[1] = 0000000000000000
(4196)               Write UREG = 0007e9fa
(4196)               Write PageReprio[506] = 0
(4198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4198)               Read Const[103] = 0000000000000001
(4200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4200)               Read Const[103] = 0000000000000001
(4202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4202)               Read Const[26] = 0000000000000400
(4202)               Write alu.WR2 = 000000000007edfb
(4202)               Write cu.Cnt = 204
(4202)               Write PHYSPG = 1fb
(4204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4204)               Read Const[1] = 0000000000000000
(4204)               Write UREG = 0007edfb
(4204)               Write PageReprio[507] = 0
(4206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4206)               Read Const[103] = 0000000000000001
(4208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4208)               Read Const[103] = 0000000000000001
(4210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4210)               Read Const[26] = 0000000000000400
(4210)               Write alu.WR2 = 000000000007f1fc
(4210)               Write cu.Cnt = 203
(4210)               Write PHYSPG = 1fc
(4212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4212)               Read Const[1] = 0000000000000000
(4212)               Write UREG = 0007f1fc
(4212)               Write PageReprio[508] = 0
(4214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4214)               Read Const[103] = 0000000000000001
(4216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4216)               Read Const[103] = 0000000000000001
(4218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4218)               Read Const[26] = 0000000000000400
(4218)               Write alu.WR2 = 000000000007f5fd
(4218)               Write cu.Cnt = 202
(4218)               Write PHYSPG = 1fd
(4220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4220)               Read Const[1] = 0000000000000000
(4220)               Write UREG = 0007f5fd
(4220)               Write PageReprio[509] = 0
(4222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4222)               Read Const[103] = 0000000000000001
(4224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4224)               Read Const[103] = 0000000000000001
(4226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4226)               Read Const[26] = 0000000000000400
(4226)               Write alu.WR2 = 000000000007f9fe
(4226)               Write cu.Cnt = 201
(4226)               Write PHYSPG = 1fe
(4228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4228)               Read Const[1] = 0000000000000000
(4228)               Write UREG = 0007f9fe
(4228)               Write PageReprio[510] = 0
(4230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4230)               Read Const[103] = 0000000000000001
(4232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4232)               Read Const[103] = 0000000000000001
(4234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4234)               Read Const[26] = 0000000000000400
(4234)               Write alu.WR2 = 000000000007fdff
(4234)               Write cu.Cnt = 200
(4234)               Write PHYSPG = 1ff
(4236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4236)               Read Const[1] = 0000000000000000
(4236)               Write UREG = 0007fdff
(4236)               Write PageReprio[511] = 0
(4238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4238)               Read Const[103] = 0000000000000001
(4240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4240)               Read Const[103] = 0000000000000001
(4242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4242)               Read Const[26] = 0000000000000400
(4242)               Write alu.WR2 = 0000000000080200
(4242)               Write cu.Cnt = 1ff
(4242)               Write PHYSPG = 200
(4244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4244)               Read Const[1] = 0000000000000000
(4244)               Write UREG = 00080200
(4244)               Write PageReprio[512] = 0
(4246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4246)               Read Const[103] = 0000000000000001
(4248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4248)               Read Const[103] = 0000000000000001
(4250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4250)               Read Const[26] = 0000000000000400
(4250)               Write alu.WR2 = 0000000000080601
(4250)               Write cu.Cnt = 1fe
(4250)               Write PHYSPG = 201
(4252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4252)               Read Const[1] = 0000000000000000
(4252)               Write UREG = 00080601
(4252)               Write PageReprio[513] = 0
(4254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4254)               Read Const[103] = 0000000000000001
(4256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4256)               Read Const[103] = 0000000000000001
(4258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4258)               Read Const[26] = 0000000000000400
(4258)               Write alu.WR2 = 0000000000080a02
(4258)               Write cu.Cnt = 1fd
(4258)               Write PHYSPG = 202
(4260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4260)               Read Const[1] = 0000000000000000
(4260)               Write UREG = 00080a02
(4260)               Write PageReprio[514] = 0
(4262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4262)               Read Const[103] = 0000000000000001
(4264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4264)               Read Const[103] = 0000000000000001
(4266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4266)               Read Const[26] = 0000000000000400
(4266)               Write alu.WR2 = 0000000000080e03
(4266)               Write cu.Cnt = 1fc
(4266)               Write PHYSPG = 203
(4268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4268)               Read Const[1] = 0000000000000000
(4268)               Write UREG = 00080e03
(4268)               Write PageReprio[515] = 0
(4270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4270)               Read Const[103] = 0000000000000001
(4272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4272)               Read Const[103] = 0000000000000001
(4274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4274)               Read Const[26] = 0000000000000400
(4274)               Write alu.WR2 = 0000000000081204
(4274)               Write cu.Cnt = 1fb
(4274)               Write PHYSPG = 204
(4276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4276)               Read Const[1] = 0000000000000000
(4276)               Write UREG = 00081204
(4276)               Write PageReprio[516] = 0
(4278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4278)               Read Const[103] = 0000000000000001
(4280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4280)               Read Const[103] = 0000000000000001
(4282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4282)               Read Const[26] = 0000000000000400
(4282)               Write alu.WR2 = 0000000000081605
(4282)               Write cu.Cnt = 1fa
(4282)               Write PHYSPG = 205
(4284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4284)               Read Const[1] = 0000000000000000
(4284)               Write UREG = 00081605
(4284)               Write PageReprio[517] = 0
(4286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4286)               Read Const[103] = 0000000000000001
(4288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4288)               Read Const[103] = 0000000000000001
(4290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4290)               Read Const[26] = 0000000000000400
(4290)               Write alu.WR2 = 0000000000081a06
(4290)               Write cu.Cnt = 1f9
(4290)               Write PHYSPG = 206
(4292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4292)               Read Const[1] = 0000000000000000
(4292)               Write UREG = 00081a06
(4292)               Write PageReprio[518] = 0
(4294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4294)               Read Const[103] = 0000000000000001
(4296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4296)               Read Const[103] = 0000000000000001
(4298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4298)               Read Const[26] = 0000000000000400
(4298)               Write alu.WR2 = 0000000000081e07
(4298)               Write cu.Cnt = 1f8
(4298)               Write PHYSPG = 207
(4300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4300)               Read Const[1] = 0000000000000000
(4300)               Write UREG = 00081e07
(4300)               Write PageReprio[519] = 0
(4302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4302)               Read Const[103] = 0000000000000001
(4304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4304)               Read Const[103] = 0000000000000001
(4306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4306)               Read Const[26] = 0000000000000400
(4306)               Write alu.WR2 = 0000000000082208
(4306)               Write cu.Cnt = 1f7
(4306)               Write PHYSPG = 208
(4308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4308)               Read Const[1] = 0000000000000000
(4308)               Write UREG = 00082208
(4308)               Write PageReprio[520] = 0
(4310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4310)               Read Const[103] = 0000000000000001
(4312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4312)               Read Const[103] = 0000000000000001
(4314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4314)               Read Const[26] = 0000000000000400
(4314)               Write alu.WR2 = 0000000000082609
(4314)               Write cu.Cnt = 1f6
(4314)               Write PHYSPG = 209
(4316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4316)               Read Const[1] = 0000000000000000
(4316)               Write UREG = 00082609
(4316)               Write PageReprio[521] = 0
(4318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4318)               Read Const[103] = 0000000000000001
(4320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4320)               Read Const[103] = 0000000000000001
(4322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4322)               Read Const[26] = 0000000000000400
(4322)               Write alu.WR2 = 0000000000082a0a
(4322)               Write cu.Cnt = 1f5
(4322)               Write PHYSPG = 20a
(4324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4324)               Read Const[1] = 0000000000000000
(4324)               Write UREG = 00082a0a
(4324)               Write PageReprio[522] = 0
(4326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4326)               Read Const[103] = 0000000000000001
(4328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4328)               Read Const[103] = 0000000000000001
(4330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4330)               Read Const[26] = 0000000000000400
(4330)               Write alu.WR2 = 0000000000082e0b
(4330)               Write cu.Cnt = 1f4
(4330)               Write PHYSPG = 20b
(4332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4332)               Read Const[1] = 0000000000000000
(4332)               Write UREG = 00082e0b
(4332)               Write PageReprio[523] = 0
(4334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4334)               Read Const[103] = 0000000000000001
(4336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4336)               Read Const[103] = 0000000000000001
(4338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4338)               Read Const[26] = 0000000000000400
(4338)               Write alu.WR2 = 000000000008320c
(4338)               Write cu.Cnt = 1f3
(4338)               Write PHYSPG = 20c
(4340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4340)               Read Const[1] = 0000000000000000
(4340)               Write UREG = 0008320c
(4340)               Write PageReprio[524] = 0
(4342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4342)               Read Const[103] = 0000000000000001
(4344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4344)               Read Const[103] = 0000000000000001
(4346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4346)               Read Const[26] = 0000000000000400
(4346)               Write alu.WR2 = 000000000008360d
(4346)               Write cu.Cnt = 1f2
(4346)               Write PHYSPG = 20d
(4348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4348)               Read Const[1] = 0000000000000000
(4348)               Write UREG = 0008360d
(4348)               Write PageReprio[525] = 0
(4350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4350)               Read Const[103] = 0000000000000001
(4352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4352)               Read Const[103] = 0000000000000001
(4354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4354)               Read Const[26] = 0000000000000400
(4354)               Write alu.WR2 = 0000000000083a0e
(4354)               Write cu.Cnt = 1f1
(4354)               Write PHYSPG = 20e
(4356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4356)               Read Const[1] = 0000000000000000
(4356)               Write UREG = 00083a0e
(4356)               Write PageReprio[526] = 0
(4358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4358)               Read Const[103] = 0000000000000001
(4360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4360)               Read Const[103] = 0000000000000001
(4362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4362)               Read Const[26] = 0000000000000400
(4362)               Write alu.WR2 = 0000000000083e0f
(4362)               Write cu.Cnt = 1f0
(4362)               Write PHYSPG = 20f
(4364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4364)               Read Const[1] = 0000000000000000
(4364)               Write UREG = 00083e0f
(4364)               Write PageReprio[527] = 0
(4366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4366)               Read Const[103] = 0000000000000001
(4368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4368)               Read Const[103] = 0000000000000001
(4370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4370)               Read Const[26] = 0000000000000400
(4370)               Write alu.WR2 = 0000000000084210
(4370)               Write cu.Cnt = 1ef
(4370)               Write PHYSPG = 210
(4372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4372)               Read Const[1] = 0000000000000000
(4372)               Write UREG = 00084210
(4372)               Write PageReprio[528] = 0
(4374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4374)               Read Const[103] = 0000000000000001
(4376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4376)               Read Const[103] = 0000000000000001
(4378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4378)               Read Const[26] = 0000000000000400
(4378)               Write alu.WR2 = 0000000000084611
(4378)               Write cu.Cnt = 1ee
(4378)               Write PHYSPG = 211
(4380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4380)               Read Const[1] = 0000000000000000
(4380)               Write UREG = 00084611
(4380)               Write PageReprio[529] = 0
(4382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4382)               Read Const[103] = 0000000000000001
(4384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4384)               Read Const[103] = 0000000000000001
(4386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4386)               Read Const[26] = 0000000000000400
(4386)               Write alu.WR2 = 0000000000084a12
(4386)               Write cu.Cnt = 1ed
(4386)               Write PHYSPG = 212
(4388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4388)               Read Const[1] = 0000000000000000
(4388)               Write UREG = 00084a12
(4388)               Write PageReprio[530] = 0
(4390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4390)               Read Const[103] = 0000000000000001
(4392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4392)               Read Const[103] = 0000000000000001
(4394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4394)               Read Const[26] = 0000000000000400
(4394)               Write alu.WR2 = 0000000000084e13
(4394)               Write cu.Cnt = 1ec
(4394)               Write PHYSPG = 213
(4396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4396)               Read Const[1] = 0000000000000000
(4396)               Write UREG = 00084e13
(4396)               Write PageReprio[531] = 0
(4398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4398)               Read Const[103] = 0000000000000001
(4400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4400)               Read Const[103] = 0000000000000001
(4402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4402)               Read Const[26] = 0000000000000400
(4402)               Write alu.WR2 = 0000000000085214
(4402)               Write cu.Cnt = 1eb
(4402)               Write PHYSPG = 214
(4404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4404)               Read Const[1] = 0000000000000000
(4404)               Write UREG = 00085214
(4404)               Write PageReprio[532] = 0
(4406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4406)               Read Const[103] = 0000000000000001
(4408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4408)               Read Const[103] = 0000000000000001
(4410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4410)               Read Const[26] = 0000000000000400
(4410)               Write alu.WR2 = 0000000000085615
(4410)               Write cu.Cnt = 1ea
(4410)               Write PHYSPG = 215
(4412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4412)               Read Const[1] = 0000000000000000
(4412)               Write UREG = 00085615
(4412)               Write PageReprio[533] = 0
(4414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4414)               Read Const[103] = 0000000000000001
(4416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4416)               Read Const[103] = 0000000000000001
(4418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4418)               Read Const[26] = 0000000000000400
(4418)               Write alu.WR2 = 0000000000085a16
(4418)               Write cu.Cnt = 1e9
(4418)               Write PHYSPG = 216
(4420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4420)               Read Const[1] = 0000000000000000
(4420)               Write UREG = 00085a16
(4420)               Write PageReprio[534] = 0
(4422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4422)               Read Const[103] = 0000000000000001
(4424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4424)               Read Const[103] = 0000000000000001
(4426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4426)               Read Const[26] = 0000000000000400
(4426)               Write alu.WR2 = 0000000000085e17
(4426)               Write cu.Cnt = 1e8
(4426)               Write PHYSPG = 217
(4428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4428)               Read Const[1] = 0000000000000000
(4428)               Write UREG = 00085e17
(4428)               Write PageReprio[535] = 0
(4430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4430)               Read Const[103] = 0000000000000001
(4432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4432)               Read Const[103] = 0000000000000001
(4434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4434)               Read Const[26] = 0000000000000400
(4434)               Write alu.WR2 = 0000000000086218
(4434)               Write cu.Cnt = 1e7
(4434)               Write PHYSPG = 218
(4436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4436)               Read Const[1] = 0000000000000000
(4436)               Write UREG = 00086218
(4436)               Write PageReprio[536] = 0
(4438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4438)               Read Const[103] = 0000000000000001
(4440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4440)               Read Const[103] = 0000000000000001
(4442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4442)               Read Const[26] = 0000000000000400
(4442)               Write alu.WR2 = 0000000000086619
(4442)               Write cu.Cnt = 1e6
(4442)               Write PHYSPG = 219
(4444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4444)               Read Const[1] = 0000000000000000
(4444)               Write UREG = 00086619
(4444)               Write PageReprio[537] = 0
(4446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4446)               Read Const[103] = 0000000000000001
(4448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4448)               Read Const[103] = 0000000000000001
(4450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4450)               Read Const[26] = 0000000000000400
(4450)               Write alu.WR2 = 0000000000086a1a
(4450)               Write cu.Cnt = 1e5
(4450)               Write PHYSPG = 21a
(4452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4452)               Read Const[1] = 0000000000000000
(4452)               Write UREG = 00086a1a
(4452)               Write PageReprio[538] = 0
(4454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4454)               Read Const[103] = 0000000000000001
(4456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4456)               Read Const[103] = 0000000000000001
(4458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4458)               Read Const[26] = 0000000000000400
(4458)               Write alu.WR2 = 0000000000086e1b
(4458)               Write cu.Cnt = 1e4
(4458)               Write PHYSPG = 21b
(4460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4460)               Read Const[1] = 0000000000000000
(4460)               Write UREG = 00086e1b
(4460)               Write PageReprio[539] = 0
(4462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4462)               Read Const[103] = 0000000000000001
(4464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4464)               Read Const[103] = 0000000000000001
(4466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4466)               Read Const[26] = 0000000000000400
(4466)               Write alu.WR2 = 000000000008721c
(4466)               Write cu.Cnt = 1e3
(4466)               Write PHYSPG = 21c
(4468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4468)               Read Const[1] = 0000000000000000
(4468)               Write UREG = 0008721c
(4468)               Write PageReprio[540] = 0
(4470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4470)               Read Const[103] = 0000000000000001
(4472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4472)               Read Const[103] = 0000000000000001
(4474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4474)               Read Const[26] = 0000000000000400
(4474)               Write alu.WR2 = 000000000008761d
(4474)               Write cu.Cnt = 1e2
(4474)               Write PHYSPG = 21d
(4476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4476)               Read Const[1] = 0000000000000000
(4476)               Write UREG = 0008761d
(4476)               Write PageReprio[541] = 0
(4478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4478)               Read Const[103] = 0000000000000001
(4480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4480)               Read Const[103] = 0000000000000001
(4482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4482)               Read Const[26] = 0000000000000400
(4482)               Write alu.WR2 = 0000000000087a1e
(4482)               Write cu.Cnt = 1e1
(4482)               Write PHYSPG = 21e
(4484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4484)               Read Const[1] = 0000000000000000
(4484)               Write UREG = 00087a1e
(4484)               Write PageReprio[542] = 0
(4486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4486)               Read Const[103] = 0000000000000001
(4488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4488)               Read Const[103] = 0000000000000001
(4490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4490)               Read Const[26] = 0000000000000400
(4490)               Write alu.WR2 = 0000000000087e1f
(4490)               Write cu.Cnt = 1e0
(4490)               Write PHYSPG = 21f
(4492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4492)               Read Const[1] = 0000000000000000
(4492)               Write UREG = 00087e1f
(4492)               Write PageReprio[543] = 0
(4494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4494)               Read Const[103] = 0000000000000001
(4496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4496)               Read Const[103] = 0000000000000001
(4498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4498)               Read Const[26] = 0000000000000400
(4498)               Write alu.WR2 = 0000000000088220
(4498)               Write cu.Cnt = 1df
(4498)               Write PHYSPG = 220
(4500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4500)               Read Const[1] = 0000000000000000
(4500)               Write UREG = 00088220
(4500)               Write PageReprio[544] = 0
(4502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4502)               Read Const[103] = 0000000000000001
(4504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4504)               Read Const[103] = 0000000000000001
(4506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4506)               Read Const[26] = 0000000000000400
(4506)               Write alu.WR2 = 0000000000088621
(4506)               Write cu.Cnt = 1de
(4506)               Write PHYSPG = 221
(4508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4508)               Read Const[1] = 0000000000000000
(4508)               Write UREG = 00088621
(4508)               Write PageReprio[545] = 0
(4510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4510)               Read Const[103] = 0000000000000001
(4512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4512)               Read Const[103] = 0000000000000001
(4514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4514)               Read Const[26] = 0000000000000400
(4514)               Write alu.WR2 = 0000000000088a22
(4514)               Write cu.Cnt = 1dd
(4514)               Write PHYSPG = 222
(4516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4516)               Read Const[1] = 0000000000000000
(4516)               Write UREG = 00088a22
(4516)               Write PageReprio[546] = 0
(4518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4518)               Read Const[103] = 0000000000000001
(4520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4520)               Read Const[103] = 0000000000000001
(4522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4522)               Read Const[26] = 0000000000000400
(4522)               Write alu.WR2 = 0000000000088e23
(4522)               Write cu.Cnt = 1dc
(4522)               Write PHYSPG = 223
(4524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4524)               Read Const[1] = 0000000000000000
(4524)               Write UREG = 00088e23
(4524)               Write PageReprio[547] = 0
(4526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4526)               Read Const[103] = 0000000000000001
(4528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4528)               Read Const[103] = 0000000000000001
(4530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4530)               Read Const[26] = 0000000000000400
(4530)               Write alu.WR2 = 0000000000089224
(4530)               Write cu.Cnt = 1db
(4530)               Write PHYSPG = 224
(4532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4532)               Read Const[1] = 0000000000000000
(4532)               Write UREG = 00089224
(4532)               Write PageReprio[548] = 0
(4534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4534)               Read Const[103] = 0000000000000001
(4536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4536)               Read Const[103] = 0000000000000001
(4538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4538)               Read Const[26] = 0000000000000400
(4538)               Write alu.WR2 = 0000000000089625
(4538)               Write cu.Cnt = 1da
(4538)               Write PHYSPG = 225
(4540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4540)               Read Const[1] = 0000000000000000
(4540)               Write UREG = 00089625
(4540)               Write PageReprio[549] = 0
(4542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4542)               Read Const[103] = 0000000000000001
(4544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4544)               Read Const[103] = 0000000000000001
(4546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4546)               Read Const[26] = 0000000000000400
(4546)               Write alu.WR2 = 0000000000089a26
(4546)               Write cu.Cnt = 1d9
(4546)               Write PHYSPG = 226
(4548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4548)               Read Const[1] = 0000000000000000
(4548)               Write UREG = 00089a26
(4548)               Write PageReprio[550] = 0
(4550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4550)               Read Const[103] = 0000000000000001
(4552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4552)               Read Const[103] = 0000000000000001
(4554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4554)               Read Const[26] = 0000000000000400
(4554)               Write alu.WR2 = 0000000000089e27
(4554)               Write cu.Cnt = 1d8
(4554)               Write PHYSPG = 227
(4556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4556)               Read Const[1] = 0000000000000000
(4556)               Write UREG = 00089e27
(4556)               Write PageReprio[551] = 0
(4558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4558)               Read Const[103] = 0000000000000001
(4560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4560)               Read Const[103] = 0000000000000001
(4562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4562)               Read Const[26] = 0000000000000400
(4562)               Write alu.WR2 = 000000000008a228
(4562)               Write cu.Cnt = 1d7
(4562)               Write PHYSPG = 228
(4564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4564)               Read Const[1] = 0000000000000000
(4564)               Write UREG = 0008a228
(4564)               Write PageReprio[552] = 0
(4566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4566)               Read Const[103] = 0000000000000001
(4568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4568)               Read Const[103] = 0000000000000001
(4570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4570)               Read Const[26] = 0000000000000400
(4570)               Write alu.WR2 = 000000000008a629
(4570)               Write cu.Cnt = 1d6
(4570)               Write PHYSPG = 229
(4572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4572)               Read Const[1] = 0000000000000000
(4572)               Write UREG = 0008a629
(4572)               Write PageReprio[553] = 0
(4574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4574)               Read Const[103] = 0000000000000001
(4576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4576)               Read Const[103] = 0000000000000001
(4578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4578)               Read Const[26] = 0000000000000400
(4578)               Write alu.WR2 = 000000000008aa2a
(4578)               Write cu.Cnt = 1d5
(4578)               Write PHYSPG = 22a
(4580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4580)               Read Const[1] = 0000000000000000
(4580)               Write UREG = 0008aa2a
(4580)               Write PageReprio[554] = 0
(4582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4582)               Read Const[103] = 0000000000000001
(4584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4584)               Read Const[103] = 0000000000000001
(4586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4586)               Read Const[26] = 0000000000000400
(4586)               Write alu.WR2 = 000000000008ae2b
(4586)               Write cu.Cnt = 1d4
(4586)               Write PHYSPG = 22b
(4588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4588)               Read Const[1] = 0000000000000000
(4588)               Write UREG = 0008ae2b
(4588)               Write PageReprio[555] = 0
(4590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4590)               Read Const[103] = 0000000000000001
(4592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4592)               Read Const[103] = 0000000000000001
(4594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4594)               Read Const[26] = 0000000000000400
(4594)               Write alu.WR2 = 000000000008b22c
(4594)               Write cu.Cnt = 1d3
(4594)               Write PHYSPG = 22c
(4596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4596)               Read Const[1] = 0000000000000000
(4596)               Write UREG = 0008b22c
(4596)               Write PageReprio[556] = 0
(4598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4598)               Read Const[103] = 0000000000000001
(4600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4600)               Read Const[103] = 0000000000000001
(4602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4602)               Read Const[26] = 0000000000000400
(4602)               Write alu.WR2 = 000000000008b62d
(4602)               Write cu.Cnt = 1d2
(4602)               Write PHYSPG = 22d
(4604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4604)               Read Const[1] = 0000000000000000
(4604)               Write UREG = 0008b62d
(4604)               Write PageReprio[557] = 0
(4606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4606)               Read Const[103] = 0000000000000001
(4608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4608)               Read Const[103] = 0000000000000001
(4610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4610)               Read Const[26] = 0000000000000400
(4610)               Write alu.WR2 = 000000000008ba2e
(4610)               Write cu.Cnt = 1d1
(4610)               Write PHYSPG = 22e
(4612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4612)               Read Const[1] = 0000000000000000
(4612)               Write UREG = 0008ba2e
(4612)               Write PageReprio[558] = 0
(4614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4614)               Read Const[103] = 0000000000000001
(4616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4616)               Read Const[103] = 0000000000000001
(4618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4618)               Read Const[26] = 0000000000000400
(4618)               Write alu.WR2 = 000000000008be2f
(4618)               Write cu.Cnt = 1d0
(4618)               Write PHYSPG = 22f
(4620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4620)               Read Const[1] = 0000000000000000
(4620)               Write UREG = 0008be2f
(4620)               Write PageReprio[559] = 0
(4622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4622)               Read Const[103] = 0000000000000001
(4624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4624)               Read Const[103] = 0000000000000001
(4626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4626)               Read Const[26] = 0000000000000400
(4626)               Write alu.WR2 = 000000000008c230
(4626)               Write cu.Cnt = 1cf
(4626)               Write PHYSPG = 230
(4628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4628)               Read Const[1] = 0000000000000000
(4628)               Write UREG = 0008c230
(4628)               Write PageReprio[560] = 0
(4630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4630)               Read Const[103] = 0000000000000001
(4632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4632)               Read Const[103] = 0000000000000001
(4634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4634)               Read Const[26] = 0000000000000400
(4634)               Write alu.WR2 = 000000000008c631
(4634)               Write cu.Cnt = 1ce
(4634)               Write PHYSPG = 231
(4636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4636)               Read Const[1] = 0000000000000000
(4636)               Write UREG = 0008c631
(4636)               Write PageReprio[561] = 0
(4638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4638)               Read Const[103] = 0000000000000001
(4640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4640)               Read Const[103] = 0000000000000001
(4642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4642)               Read Const[26] = 0000000000000400
(4642)               Write alu.WR2 = 000000000008ca32
(4642)               Write cu.Cnt = 1cd
(4642)               Write PHYSPG = 232
(4644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4644)               Read Const[1] = 0000000000000000
(4644)               Write UREG = 0008ca32
(4644)               Write PageReprio[562] = 0
(4646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4646)               Read Const[103] = 0000000000000001
(4648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4648)               Read Const[103] = 0000000000000001
(4650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4650)               Read Const[26] = 0000000000000400
(4650)               Write alu.WR2 = 000000000008ce33
(4650)               Write cu.Cnt = 1cc
(4650)               Write PHYSPG = 233
(4652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4652)               Read Const[1] = 0000000000000000
(4652)               Write UREG = 0008ce33
(4652)               Write PageReprio[563] = 0
(4654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4654)               Read Const[103] = 0000000000000001
(4656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4656)               Read Const[103] = 0000000000000001
(4658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4658)               Read Const[26] = 0000000000000400
(4658)               Write alu.WR2 = 000000000008d234
(4658)               Write cu.Cnt = 1cb
(4658)               Write PHYSPG = 234
(4660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4660)               Read Const[1] = 0000000000000000
(4660)               Write UREG = 0008d234
(4660)               Write PageReprio[564] = 0
(4662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4662)               Read Const[103] = 0000000000000001
(4664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4664)               Read Const[103] = 0000000000000001
(4666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4666)               Read Const[26] = 0000000000000400
(4666)               Write alu.WR2 = 000000000008d635
(4666)               Write cu.Cnt = 1ca
(4666)               Write PHYSPG = 235
(4668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4668)               Read Const[1] = 0000000000000000
(4668)               Write UREG = 0008d635
(4668)               Write PageReprio[565] = 0
(4670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4670)               Read Const[103] = 0000000000000001
(4672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4672)               Read Const[103] = 0000000000000001
(4674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4674)               Read Const[26] = 0000000000000400
(4674)               Write alu.WR2 = 000000000008da36
(4674)               Write cu.Cnt = 1c9
(4674)               Write PHYSPG = 236
(4676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4676)               Read Const[1] = 0000000000000000
(4676)               Write UREG = 0008da36
(4676)               Write PageReprio[566] = 0
(4678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4678)               Read Const[103] = 0000000000000001
(4680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4680)               Read Const[103] = 0000000000000001
(4682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4682)               Read Const[26] = 0000000000000400
(4682)               Write alu.WR2 = 000000000008de37
(4682)               Write cu.Cnt = 1c8
(4682)               Write PHYSPG = 237
(4684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4684)               Read Const[1] = 0000000000000000
(4684)               Write UREG = 0008de37
(4684)               Write PageReprio[567] = 0
(4686) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4686)               Read Const[103] = 0000000000000001
(4688) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4688)               Read Const[103] = 0000000000000001
(4690) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4690)               Read Const[26] = 0000000000000400
(4690)               Write alu.WR2 = 000000000008e238
(4690)               Write cu.Cnt = 1c7
(4690)               Write PHYSPG = 238
(4692) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4692)               Read Const[1] = 0000000000000000
(4692)               Write UREG = 0008e238
(4692)               Write PageReprio[568] = 0
(4694) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4694)               Read Const[103] = 0000000000000001
(4696) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4696)               Read Const[103] = 0000000000000001
(4698) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4698)               Read Const[26] = 0000000000000400
(4698)               Write alu.WR2 = 000000000008e639
(4698)               Write cu.Cnt = 1c6
(4698)               Write PHYSPG = 239
(4700) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4700)               Read Const[1] = 0000000000000000
(4700)               Write UREG = 0008e639
(4700)               Write PageReprio[569] = 0
(4702) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4702)               Read Const[103] = 0000000000000001
(4704) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4704)               Read Const[103] = 0000000000000001
(4706) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4706)               Read Const[26] = 0000000000000400
(4706)               Write alu.WR2 = 000000000008ea3a
(4706)               Write cu.Cnt = 1c5
(4706)               Write PHYSPG = 23a
(4708) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4708)               Read Const[1] = 0000000000000000
(4708)               Write UREG = 0008ea3a
(4708)               Write PageReprio[570] = 0
(4710) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4710)               Read Const[103] = 0000000000000001
(4712) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4712)               Read Const[103] = 0000000000000001
(4714) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4714)               Read Const[26] = 0000000000000400
(4714)               Write alu.WR2 = 000000000008ee3b
(4714)               Write cu.Cnt = 1c4
(4714)               Write PHYSPG = 23b
(4716) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4716)               Read Const[1] = 0000000000000000
(4716)               Write UREG = 0008ee3b
(4716)               Write PageReprio[571] = 0
(4718) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4718)               Read Const[103] = 0000000000000001
(4720) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4720)               Read Const[103] = 0000000000000001
(4722) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4722)               Read Const[26] = 0000000000000400
(4722)               Write alu.WR2 = 000000000008f23c
(4722)               Write cu.Cnt = 1c3
(4722)               Write PHYSPG = 23c
(4724) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4724)               Read Const[1] = 0000000000000000
(4724)               Write UREG = 0008f23c
(4724)               Write PageReprio[572] = 0
(4726) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4726)               Read Const[103] = 0000000000000001
(4728) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4728)               Read Const[103] = 0000000000000001
(4730) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4730)               Read Const[26] = 0000000000000400
(4730)               Write alu.WR2 = 000000000008f63d
(4730)               Write cu.Cnt = 1c2
(4730)               Write PHYSPG = 23d
(4732) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4732)               Read Const[1] = 0000000000000000
(4732)               Write UREG = 0008f63d
(4732)               Write PageReprio[573] = 0
(4734) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4734)               Read Const[103] = 0000000000000001
(4736) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4736)               Read Const[103] = 0000000000000001
(4738) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4738)               Read Const[26] = 0000000000000400
(4738)               Write alu.WR2 = 000000000008fa3e
(4738)               Write cu.Cnt = 1c1
(4738)               Write PHYSPG = 23e
(4740) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4740)               Read Const[1] = 0000000000000000
(4740)               Write UREG = 0008fa3e
(4740)               Write PageReprio[574] = 0
(4742) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4742)               Read Const[103] = 0000000000000001
(4744) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4744)               Read Const[103] = 0000000000000001
(4746) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4746)               Read Const[26] = 0000000000000400
(4746)               Write alu.WR2 = 000000000008fe3f
(4746)               Write cu.Cnt = 1c0
(4746)               Write PHYSPG = 23f
(4748) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4748)               Read Const[1] = 0000000000000000
(4748)               Write UREG = 0008fe3f
(4748)               Write PageReprio[575] = 0
(4750) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4750)               Read Const[103] = 0000000000000001
(4752) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4752)               Read Const[103] = 0000000000000001
(4754) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4754)               Read Const[26] = 0000000000000400
(4754)               Write alu.WR2 = 0000000000090240
(4754)               Write cu.Cnt = 1bf
(4754)               Write PHYSPG = 240
(4756) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4756)               Read Const[1] = 0000000000000000
(4756)               Write UREG = 00090240
(4756)               Write PageReprio[576] = 0
(4758) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4758)               Read Const[103] = 0000000000000001
(4760) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4760)               Read Const[103] = 0000000000000001
(4762) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4762)               Read Const[26] = 0000000000000400
(4762)               Write alu.WR2 = 0000000000090641
(4762)               Write cu.Cnt = 1be
(4762)               Write PHYSPG = 241
(4764) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4764)               Read Const[1] = 0000000000000000
(4764)               Write UREG = 00090641
(4764)               Write PageReprio[577] = 0
(4766) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4766)               Read Const[103] = 0000000000000001
(4768) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4768)               Read Const[103] = 0000000000000001
(4770) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4770)               Read Const[26] = 0000000000000400
(4770)               Write alu.WR2 = 0000000000090a42
(4770)               Write cu.Cnt = 1bd
(4770)               Write PHYSPG = 242
(4772) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4772)               Read Const[1] = 0000000000000000
(4772)               Write UREG = 00090a42
(4772)               Write PageReprio[578] = 0
(4774) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4774)               Read Const[103] = 0000000000000001
(4776) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4776)               Read Const[103] = 0000000000000001
(4778) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4778)               Read Const[26] = 0000000000000400
(4778)               Write alu.WR2 = 0000000000090e43
(4778)               Write cu.Cnt = 1bc
(4778)               Write PHYSPG = 243
(4780) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4780)               Read Const[1] = 0000000000000000
(4780)               Write UREG = 00090e43
(4780)               Write PageReprio[579] = 0
(4782) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4782)               Read Const[103] = 0000000000000001
(4784) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4784)               Read Const[103] = 0000000000000001
(4786) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4786)               Read Const[26] = 0000000000000400
(4786)               Write alu.WR2 = 0000000000091244
(4786)               Write cu.Cnt = 1bb
(4786)               Write PHYSPG = 244
(4788) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4788)               Read Const[1] = 0000000000000000
(4788)               Write UREG = 00091244
(4788)               Write PageReprio[580] = 0
(4790) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4790)               Read Const[103] = 0000000000000001
(4792) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4792)               Read Const[103] = 0000000000000001
(4794) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4794)               Read Const[26] = 0000000000000400
(4794)               Write alu.WR2 = 0000000000091645
(4794)               Write cu.Cnt = 1ba
(4794)               Write PHYSPG = 245
(4796) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4796)               Read Const[1] = 0000000000000000
(4796)               Write UREG = 00091645
(4796)               Write PageReprio[581] = 0
(4798) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4798)               Read Const[103] = 0000000000000001
(4800) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4800)               Read Const[103] = 0000000000000001
(4802) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4802)               Read Const[26] = 0000000000000400
(4802)               Write alu.WR2 = 0000000000091a46
(4802)               Write cu.Cnt = 1b9
(4802)               Write PHYSPG = 246
(4804) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4804)               Read Const[1] = 0000000000000000
(4804)               Write UREG = 00091a46
(4804)               Write PageReprio[582] = 0
(4806) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4806)               Read Const[103] = 0000000000000001
(4808) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4808)               Read Const[103] = 0000000000000001
(4810) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4810)               Read Const[26] = 0000000000000400
(4810)               Write alu.WR2 = 0000000000091e47
(4810)               Write cu.Cnt = 1b8
(4810)               Write PHYSPG = 247
(4812) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4812)               Read Const[1] = 0000000000000000
(4812)               Write UREG = 00091e47
(4812)               Write PageReprio[583] = 0
(4814) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4814)               Read Const[103] = 0000000000000001
(4816) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4816)               Read Const[103] = 0000000000000001
(4818) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4818)               Read Const[26] = 0000000000000400
(4818)               Write alu.WR2 = 0000000000092248
(4818)               Write cu.Cnt = 1b7
(4818)               Write PHYSPG = 248
(4820) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4820)               Read Const[1] = 0000000000000000
(4820)               Write UREG = 00092248
(4820)               Write PageReprio[584] = 0
(4822) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4822)               Read Const[103] = 0000000000000001
(4824) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4824)               Read Const[103] = 0000000000000001
(4826) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4826)               Read Const[26] = 0000000000000400
(4826)               Write alu.WR2 = 0000000000092649
(4826)               Write cu.Cnt = 1b6
(4826)               Write PHYSPG = 249
(4828) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4828)               Read Const[1] = 0000000000000000
(4828)               Write UREG = 00092649
(4828)               Write PageReprio[585] = 0
(4830) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4830)               Read Const[103] = 0000000000000001
(4832) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4832)               Read Const[103] = 0000000000000001
(4834) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4834)               Read Const[26] = 0000000000000400
(4834)               Write alu.WR2 = 0000000000092a4a
(4834)               Write cu.Cnt = 1b5
(4834)               Write PHYSPG = 24a
(4836) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4836)               Read Const[1] = 0000000000000000
(4836)               Write UREG = 00092a4a
(4836)               Write PageReprio[586] = 0
(4838) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4838)               Read Const[103] = 0000000000000001
(4840) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4840)               Read Const[103] = 0000000000000001
(4842) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4842)               Read Const[26] = 0000000000000400
(4842)               Write alu.WR2 = 0000000000092e4b
(4842)               Write cu.Cnt = 1b4
(4842)               Write PHYSPG = 24b
(4844) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4844)               Read Const[1] = 0000000000000000
(4844)               Write UREG = 00092e4b
(4844)               Write PageReprio[587] = 0
(4846) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4846)               Read Const[103] = 0000000000000001
(4848) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4848)               Read Const[103] = 0000000000000001
(4850) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4850)               Read Const[26] = 0000000000000400
(4850)               Write alu.WR2 = 000000000009324c
(4850)               Write cu.Cnt = 1b3
(4850)               Write PHYSPG = 24c
(4852) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4852)               Read Const[1] = 0000000000000000
(4852)               Write UREG = 0009324c
(4852)               Write PageReprio[588] = 0
(4854) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4854)               Read Const[103] = 0000000000000001
(4856) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4856)               Read Const[103] = 0000000000000001
(4858) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4858)               Read Const[26] = 0000000000000400
(4858)               Write alu.WR2 = 000000000009364d
(4858)               Write cu.Cnt = 1b2
(4858)               Write PHYSPG = 24d
(4860) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4860)               Read Const[1] = 0000000000000000
(4860)               Write UREG = 0009364d
(4860)               Write PageReprio[589] = 0
(4862) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4862)               Read Const[103] = 0000000000000001
(4864) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4864)               Read Const[103] = 0000000000000001
(4866) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4866)               Read Const[26] = 0000000000000400
(4866)               Write alu.WR2 = 0000000000093a4e
(4866)               Write cu.Cnt = 1b1
(4866)               Write PHYSPG = 24e
(4868) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4868)               Read Const[1] = 0000000000000000
(4868)               Write UREG = 00093a4e
(4868)               Write PageReprio[590] = 0
(4870) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4870)               Read Const[103] = 0000000000000001
(4872) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4872)               Read Const[103] = 0000000000000001
(4874) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4874)               Read Const[26] = 0000000000000400
(4874)               Write alu.WR2 = 0000000000093e4f
(4874)               Write cu.Cnt = 1b0
(4874)               Write PHYSPG = 24f
(4876) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4876)               Read Const[1] = 0000000000000000
(4876)               Write UREG = 00093e4f
(4876)               Write PageReprio[591] = 0
(4878) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4878)               Read Const[103] = 0000000000000001
(4880) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4880)               Read Const[103] = 0000000000000001
(4882) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4882)               Read Const[26] = 0000000000000400
(4882)               Write alu.WR2 = 0000000000094250
(4882)               Write cu.Cnt = 1af
(4882)               Write PHYSPG = 250
(4884) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4884)               Read Const[1] = 0000000000000000
(4884)               Write UREG = 00094250
(4884)               Write PageReprio[592] = 0
(4886) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4886)               Read Const[103] = 0000000000000001
(4888) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4888)               Read Const[103] = 0000000000000001
(4890) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4890)               Read Const[26] = 0000000000000400
(4890)               Write alu.WR2 = 0000000000094651
(4890)               Write cu.Cnt = 1ae
(4890)               Write PHYSPG = 251
(4892) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4892)               Read Const[1] = 0000000000000000
(4892)               Write UREG = 00094651
(4892)               Write PageReprio[593] = 0
(4894) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4894)               Read Const[103] = 0000000000000001
(4896) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4896)               Read Const[103] = 0000000000000001
(4898) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4898)               Read Const[26] = 0000000000000400
(4898)               Write alu.WR2 = 0000000000094a52
(4898)               Write cu.Cnt = 1ad
(4898)               Write PHYSPG = 252
(4900) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4900)               Read Const[1] = 0000000000000000
(4900)               Write UREG = 00094a52
(4900)               Write PageReprio[594] = 0
(4902) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4902)               Read Const[103] = 0000000000000001
(4904) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4904)               Read Const[103] = 0000000000000001
(4906) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4906)               Read Const[26] = 0000000000000400
(4906)               Write alu.WR2 = 0000000000094e53
(4906)               Write cu.Cnt = 1ac
(4906)               Write PHYSPG = 253
(4908) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4908)               Read Const[1] = 0000000000000000
(4908)               Write UREG = 00094e53
(4908)               Write PageReprio[595] = 0
(4910) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4910)               Read Const[103] = 0000000000000001
(4912) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4912)               Read Const[103] = 0000000000000001
(4914) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4914)               Read Const[26] = 0000000000000400
(4914)               Write alu.WR2 = 0000000000095254
(4914)               Write cu.Cnt = 1ab
(4914)               Write PHYSPG = 254
(4916) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4916)               Read Const[1] = 0000000000000000
(4916)               Write UREG = 00095254
(4916)               Write PageReprio[596] = 0
(4918) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4918)               Read Const[103] = 0000000000000001
(4920) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4920)               Read Const[103] = 0000000000000001
(4922) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4922)               Read Const[26] = 0000000000000400
(4922)               Write alu.WR2 = 0000000000095655
(4922)               Write cu.Cnt = 1aa
(4922)               Write PHYSPG = 255
(4924) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4924)               Read Const[1] = 0000000000000000
(4924)               Write UREG = 00095655
(4924)               Write PageReprio[597] = 0
(4926) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4926)               Read Const[103] = 0000000000000001
(4928) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4928)               Read Const[103] = 0000000000000001
(4930) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4930)               Read Const[26] = 0000000000000400
(4930)               Write alu.WR2 = 0000000000095a56
(4930)               Write cu.Cnt = 1a9
(4930)               Write PHYSPG = 256
(4932) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4932)               Read Const[1] = 0000000000000000
(4932)               Write UREG = 00095a56
(4932)               Write PageReprio[598] = 0
(4934) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4934)               Read Const[103] = 0000000000000001
(4936) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4936)               Read Const[103] = 0000000000000001
(4938) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4938)               Read Const[26] = 0000000000000400
(4938)               Write alu.WR2 = 0000000000095e57
(4938)               Write cu.Cnt = 1a8
(4938)               Write PHYSPG = 257
(4940) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4940)               Read Const[1] = 0000000000000000
(4940)               Write UREG = 00095e57
(4940)               Write PageReprio[599] = 0
(4942) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4942)               Read Const[103] = 0000000000000001
(4944) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4944)               Read Const[103] = 0000000000000001
(4946) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4946)               Read Const[26] = 0000000000000400
(4946)               Write alu.WR2 = 0000000000096258
(4946)               Write cu.Cnt = 1a7
(4946)               Write PHYSPG = 258
(4948) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4948)               Read Const[1] = 0000000000000000
(4948)               Write UREG = 00096258
(4948)               Write PageReprio[600] = 0
(4950) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4950)               Read Const[103] = 0000000000000001
(4952) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4952)               Read Const[103] = 0000000000000001
(4954) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4954)               Read Const[26] = 0000000000000400
(4954)               Write alu.WR2 = 0000000000096659
(4954)               Write cu.Cnt = 1a6
(4954)               Write PHYSPG = 259
(4956) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4956)               Read Const[1] = 0000000000000000
(4956)               Write UREG = 00096659
(4956)               Write PageReprio[601] = 0
(4958) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4958)               Read Const[103] = 0000000000000001
(4960) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4960)               Read Const[103] = 0000000000000001
(4962) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4962)               Read Const[26] = 0000000000000400
(4962)               Write alu.WR2 = 0000000000096a5a
(4962)               Write cu.Cnt = 1a5
(4962)               Write PHYSPG = 25a
(4964) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4964)               Read Const[1] = 0000000000000000
(4964)               Write UREG = 00096a5a
(4964)               Write PageReprio[602] = 0
(4966) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4966)               Read Const[103] = 0000000000000001
(4968) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4968)               Read Const[103] = 0000000000000001
(4970) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4970)               Read Const[26] = 0000000000000400
(4970)               Write alu.WR2 = 0000000000096e5b
(4970)               Write cu.Cnt = 1a4
(4970)               Write PHYSPG = 25b
(4972) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4972)               Read Const[1] = 0000000000000000
(4972)               Write UREG = 00096e5b
(4972)               Write PageReprio[603] = 0
(4974) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4974)               Read Const[103] = 0000000000000001
(4976) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4976)               Read Const[103] = 0000000000000001
(4978) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4978)               Read Const[26] = 0000000000000400
(4978)               Write alu.WR2 = 000000000009725c
(4978)               Write cu.Cnt = 1a3
(4978)               Write PHYSPG = 25c
(4980) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4980)               Read Const[1] = 0000000000000000
(4980)               Write UREG = 0009725c
(4980)               Write PageReprio[604] = 0
(4982) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4982)               Read Const[103] = 0000000000000001
(4984) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4984)               Read Const[103] = 0000000000000001
(4986) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4986)               Read Const[26] = 0000000000000400
(4986)               Write alu.WR2 = 000000000009765d
(4986)               Write cu.Cnt = 1a2
(4986)               Write PHYSPG = 25d
(4988) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4988)               Read Const[1] = 0000000000000000
(4988)               Write UREG = 0009765d
(4988)               Write PageReprio[605] = 0
(4990) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4990)               Read Const[103] = 0000000000000001
(4992) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(4992)               Read Const[103] = 0000000000000001
(4994) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(4994)               Read Const[26] = 0000000000000400
(4994)               Write alu.WR2 = 0000000000097a5e
(4994)               Write cu.Cnt = 1a1
(4994)               Write PHYSPG = 25e
(4996) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(4996)               Read Const[1] = 0000000000000000
(4996)               Write UREG = 00097a5e
(4996)               Write PageReprio[606] = 0
(4998) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(4998)               Read Const[103] = 0000000000000001
(5000) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5000)               Read Const[103] = 0000000000000001
(5002) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5002)               Read Const[26] = 0000000000000400
(5002)               Write alu.WR2 = 0000000000097e5f
(5002)               Write cu.Cnt = 1a0
(5002)               Write PHYSPG = 25f
(5004) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5004)               Read Const[1] = 0000000000000000
(5004)               Write UREG = 00097e5f
(5004)               Write PageReprio[607] = 0
(5006) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5006)               Read Const[103] = 0000000000000001
(5008) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5008)               Read Const[103] = 0000000000000001
(5010) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5010)               Read Const[26] = 0000000000000400
(5010)               Write alu.WR2 = 0000000000098260
(5010)               Write cu.Cnt = 19f
(5010)               Write PHYSPG = 260
(5012) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5012)               Read Const[1] = 0000000000000000
(5012)               Write UREG = 00098260
(5012)               Write PageReprio[608] = 0
(5014) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5014)               Read Const[103] = 0000000000000001
(5016) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5016)               Read Const[103] = 0000000000000001
(5018) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5018)               Read Const[26] = 0000000000000400
(5018)               Write alu.WR2 = 0000000000098661
(5018)               Write cu.Cnt = 19e
(5018)               Write PHYSPG = 261
(5020) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5020)               Read Const[1] = 0000000000000000
(5020)               Write UREG = 00098661
(5020)               Write PageReprio[609] = 0
(5022) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5022)               Read Const[103] = 0000000000000001
(5024) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5024)               Read Const[103] = 0000000000000001
(5026) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5026)               Read Const[26] = 0000000000000400
(5026)               Write alu.WR2 = 0000000000098a62
(5026)               Write cu.Cnt = 19d
(5026)               Write PHYSPG = 262
(5028) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5028)               Read Const[1] = 0000000000000000
(5028)               Write UREG = 00098a62
(5028)               Write PageReprio[610] = 0
(5030) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5030)               Read Const[103] = 0000000000000001
(5032) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5032)               Read Const[103] = 0000000000000001
(5034) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5034)               Read Const[26] = 0000000000000400
(5034)               Write alu.WR2 = 0000000000098e63
(5034)               Write cu.Cnt = 19c
(5034)               Write PHYSPG = 263
(5036) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5036)               Read Const[1] = 0000000000000000
(5036)               Write UREG = 00098e63
(5036)               Write PageReprio[611] = 0
(5038) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5038)               Read Const[103] = 0000000000000001
(5040) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5040)               Read Const[103] = 0000000000000001
(5042) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5042)               Read Const[26] = 0000000000000400
(5042)               Write alu.WR2 = 0000000000099264
(5042)               Write cu.Cnt = 19b
(5042)               Write PHYSPG = 264
(5044) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5044)               Read Const[1] = 0000000000000000
(5044)               Write UREG = 00099264
(5044)               Write PageReprio[612] = 0
(5046) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5046)               Read Const[103] = 0000000000000001
(5048) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5048)               Read Const[103] = 0000000000000001
(5050) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5050)               Read Const[26] = 0000000000000400
(5050)               Write alu.WR2 = 0000000000099665
(5050)               Write cu.Cnt = 19a
(5050)               Write PHYSPG = 265
(5052) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5052)               Read Const[1] = 0000000000000000
(5052)               Write UREG = 00099665
(5052)               Write PageReprio[613] = 0
(5054) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5054)               Read Const[103] = 0000000000000001
(5056) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5056)               Read Const[103] = 0000000000000001
(5058) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5058)               Read Const[26] = 0000000000000400
(5058)               Write alu.WR2 = 0000000000099a66
(5058)               Write cu.Cnt = 199
(5058)               Write PHYSPG = 266
(5060) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5060)               Read Const[1] = 0000000000000000
(5060)               Write UREG = 00099a66
(5060)               Write PageReprio[614] = 0
(5062) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5062)               Read Const[103] = 0000000000000001
(5064) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5064)               Read Const[103] = 0000000000000001
(5066) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5066)               Read Const[26] = 0000000000000400
(5066)               Write alu.WR2 = 0000000000099e67
(5066)               Write cu.Cnt = 198
(5066)               Write PHYSPG = 267
(5068) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5068)               Read Const[1] = 0000000000000000
(5068)               Write UREG = 00099e67
(5068)               Write PageReprio[615] = 0
(5070) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5070)               Read Const[103] = 0000000000000001
(5072) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5072)               Read Const[103] = 0000000000000001
(5074) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5074)               Read Const[26] = 0000000000000400
(5074)               Write alu.WR2 = 000000000009a268
(5074)               Write cu.Cnt = 197
(5074)               Write PHYSPG = 268
(5076) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5076)               Read Const[1] = 0000000000000000
(5076)               Write UREG = 0009a268
(5076)               Write PageReprio[616] = 0
(5078) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5078)               Read Const[103] = 0000000000000001
(5080) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5080)               Read Const[103] = 0000000000000001
(5082) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5082)               Read Const[26] = 0000000000000400
(5082)               Write alu.WR2 = 000000000009a669
(5082)               Write cu.Cnt = 196
(5082)               Write PHYSPG = 269
(5084) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5084)               Read Const[1] = 0000000000000000
(5084)               Write UREG = 0009a669
(5084)               Write PageReprio[617] = 0
(5086) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5086)               Read Const[103] = 0000000000000001
(5088) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5088)               Read Const[103] = 0000000000000001
(5090) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5090)               Read Const[26] = 0000000000000400
(5090)               Write alu.WR2 = 000000000009aa6a
(5090)               Write cu.Cnt = 195
(5090)               Write PHYSPG = 26a
(5092) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5092)               Read Const[1] = 0000000000000000
(5092)               Write UREG = 0009aa6a
(5092)               Write PageReprio[618] = 0
(5094) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5094)               Read Const[103] = 0000000000000001
(5096) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5096)               Read Const[103] = 0000000000000001
(5098) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5098)               Read Const[26] = 0000000000000400
(5098)               Write alu.WR2 = 000000000009ae6b
(5098)               Write cu.Cnt = 194
(5098)               Write PHYSPG = 26b
(5100) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5100)               Read Const[1] = 0000000000000000
(5100)               Write UREG = 0009ae6b
(5100)               Write PageReprio[619] = 0
(5102) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5102)               Read Const[103] = 0000000000000001
(5104) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5104)               Read Const[103] = 0000000000000001
(5106) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5106)               Read Const[26] = 0000000000000400
(5106)               Write alu.WR2 = 000000000009b26c
(5106)               Write cu.Cnt = 193
(5106)               Write PHYSPG = 26c
(5108) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5108)               Read Const[1] = 0000000000000000
(5108)               Write UREG = 0009b26c
(5108)               Write PageReprio[620] = 0
(5110) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5110)               Read Const[103] = 0000000000000001
(5112) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5112)               Read Const[103] = 0000000000000001
(5114) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5114)               Read Const[26] = 0000000000000400
(5114)               Write alu.WR2 = 000000000009b66d
(5114)               Write cu.Cnt = 192
(5114)               Write PHYSPG = 26d
(5116) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5116)               Read Const[1] = 0000000000000000
(5116)               Write UREG = 0009b66d
(5116)               Write PageReprio[621] = 0
(5118) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5118)               Read Const[103] = 0000000000000001
(5120) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5120)               Read Const[103] = 0000000000000001
(5122) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5122)               Read Const[26] = 0000000000000400
(5122)               Write alu.WR2 = 000000000009ba6e
(5122)               Write cu.Cnt = 191
(5122)               Write PHYSPG = 26e
(5124) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5124)               Read Const[1] = 0000000000000000
(5124)               Write UREG = 0009ba6e
(5124)               Write PageReprio[622] = 0
(5126) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5126)               Read Const[103] = 0000000000000001
(5128) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5128)               Read Const[103] = 0000000000000001
(5130) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5130)               Read Const[26] = 0000000000000400
(5130)               Write alu.WR2 = 000000000009be6f
(5130)               Write cu.Cnt = 190
(5130)               Write PHYSPG = 26f
(5132) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5132)               Read Const[1] = 0000000000000000
(5132)               Write UREG = 0009be6f
(5132)               Write PageReprio[623] = 0
(5134) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5134)               Read Const[103] = 0000000000000001
(5136) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5136)               Read Const[103] = 0000000000000001
(5138) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5138)               Read Const[26] = 0000000000000400
(5138)               Write alu.WR2 = 000000000009c270
(5138)               Write cu.Cnt = 18f
(5138)               Write PHYSPG = 270
(5140) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5140)               Read Const[1] = 0000000000000000
(5140)               Write UREG = 0009c270
(5140)               Write PageReprio[624] = 0
(5142) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5142)               Read Const[103] = 0000000000000001
(5144) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5144)               Read Const[103] = 0000000000000001
(5146) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5146)               Read Const[26] = 0000000000000400
(5146)               Write alu.WR2 = 000000000009c671
(5146)               Write cu.Cnt = 18e
(5146)               Write PHYSPG = 271
(5148) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5148)               Read Const[1] = 0000000000000000
(5148)               Write UREG = 0009c671
(5148)               Write PageReprio[625] = 0
(5150) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5150)               Read Const[103] = 0000000000000001
(5152) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5152)               Read Const[103] = 0000000000000001
(5154) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5154)               Read Const[26] = 0000000000000400
(5154)               Write alu.WR2 = 000000000009ca72
(5154)               Write cu.Cnt = 18d
(5154)               Write PHYSPG = 272
(5156) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5156)               Read Const[1] = 0000000000000000
(5156)               Write UREG = 0009ca72
(5156)               Write PageReprio[626] = 0
(5158) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5158)               Read Const[103] = 0000000000000001
(5160) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5160)               Read Const[103] = 0000000000000001
(5162) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5162)               Read Const[26] = 0000000000000400
(5162)               Write alu.WR2 = 000000000009ce73
(5162)               Write cu.Cnt = 18c
(5162)               Write PHYSPG = 273
(5164) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5164)               Read Const[1] = 0000000000000000
(5164)               Write UREG = 0009ce73
(5164)               Write PageReprio[627] = 0
(5166) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5166)               Read Const[103] = 0000000000000001
(5168) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5168)               Read Const[103] = 0000000000000001
(5170) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5170)               Read Const[26] = 0000000000000400
(5170)               Write alu.WR2 = 000000000009d274
(5170)               Write cu.Cnt = 18b
(5170)               Write PHYSPG = 274
(5172) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5172)               Read Const[1] = 0000000000000000
(5172)               Write UREG = 0009d274
(5172)               Write PageReprio[628] = 0
(5174) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5174)               Read Const[103] = 0000000000000001
(5176) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5176)               Read Const[103] = 0000000000000001
(5178) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5178)               Read Const[26] = 0000000000000400
(5178)               Write alu.WR2 = 000000000009d675
(5178)               Write cu.Cnt = 18a
(5178)               Write PHYSPG = 275
(5180) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5180)               Read Const[1] = 0000000000000000
(5180)               Write UREG = 0009d675
(5180)               Write PageReprio[629] = 0
(5182) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5182)               Read Const[103] = 0000000000000001
(5184) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5184)               Read Const[103] = 0000000000000001
(5186) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5186)               Read Const[26] = 0000000000000400
(5186)               Write alu.WR2 = 000000000009da76
(5186)               Write cu.Cnt = 189
(5186)               Write PHYSPG = 276
(5188) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5188)               Read Const[1] = 0000000000000000
(5188)               Write UREG = 0009da76
(5188)               Write PageReprio[630] = 0
(5190) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5190)               Read Const[103] = 0000000000000001
(5192) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5192)               Read Const[103] = 0000000000000001
(5194) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5194)               Read Const[26] = 0000000000000400
(5194)               Write alu.WR2 = 000000000009de77
(5194)               Write cu.Cnt = 188
(5194)               Write PHYSPG = 277
(5196) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5196)               Read Const[1] = 0000000000000000
(5196)               Write UREG = 0009de77
(5196)               Write PageReprio[631] = 0
(5198) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5198)               Read Const[103] = 0000000000000001
(5200) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5200)               Read Const[103] = 0000000000000001
(5202) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5202)               Read Const[26] = 0000000000000400
(5202)               Write alu.WR2 = 000000000009e278
(5202)               Write cu.Cnt = 187
(5202)               Write PHYSPG = 278
(5204) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5204)               Read Const[1] = 0000000000000000
(5204)               Write UREG = 0009e278
(5204)               Write PageReprio[632] = 0
(5206) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5206)               Read Const[103] = 0000000000000001
(5208) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5208)               Read Const[103] = 0000000000000001
(5210) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5210)               Read Const[26] = 0000000000000400
(5210)               Write alu.WR2 = 000000000009e679
(5210)               Write cu.Cnt = 186
(5210)               Write PHYSPG = 279
(5212) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5212)               Read Const[1] = 0000000000000000
(5212)               Write UREG = 0009e679
(5212)               Write PageReprio[633] = 0
(5214) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5214)               Read Const[103] = 0000000000000001
(5216) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5216)               Read Const[103] = 0000000000000001
(5218) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5218)               Read Const[26] = 0000000000000400
(5218)               Write alu.WR2 = 000000000009ea7a
(5218)               Write cu.Cnt = 185
(5218)               Write PHYSPG = 27a
(5220) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5220)               Read Const[1] = 0000000000000000
(5220)               Write UREG = 0009ea7a
(5220)               Write PageReprio[634] = 0
(5222) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5222)               Read Const[103] = 0000000000000001
(5224) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5224)               Read Const[103] = 0000000000000001
(5226) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5226)               Read Const[26] = 0000000000000400
(5226)               Write alu.WR2 = 000000000009ee7b
(5226)               Write cu.Cnt = 184
(5226)               Write PHYSPG = 27b
(5228) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5228)               Read Const[1] = 0000000000000000
(5228)               Write UREG = 0009ee7b
(5228)               Write PageReprio[635] = 0
(5230) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5230)               Read Const[103] = 0000000000000001
(5232) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5232)               Read Const[103] = 0000000000000001
(5234) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5234)               Read Const[26] = 0000000000000400
(5234)               Write alu.WR2 = 000000000009f27c
(5234)               Write cu.Cnt = 183
(5234)               Write PHYSPG = 27c
(5236) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5236)               Read Const[1] = 0000000000000000
(5236)               Write UREG = 0009f27c
(5236)               Write PageReprio[636] = 0
(5238) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5238)               Read Const[103] = 0000000000000001
(5240) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5240)               Read Const[103] = 0000000000000001
(5242) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5242)               Read Const[26] = 0000000000000400
(5242)               Write alu.WR2 = 000000000009f67d
(5242)               Write cu.Cnt = 182
(5242)               Write PHYSPG = 27d
(5244) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5244)               Read Const[1] = 0000000000000000
(5244)               Write UREG = 0009f67d
(5244)               Write PageReprio[637] = 0
(5246) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5246)               Read Const[103] = 0000000000000001
(5248) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5248)               Read Const[103] = 0000000000000001
(5250) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5250)               Read Const[26] = 0000000000000400
(5250)               Write alu.WR2 = 000000000009fa7e
(5250)               Write cu.Cnt = 181
(5250)               Write PHYSPG = 27e
(5252) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5252)               Read Const[1] = 0000000000000000
(5252)               Write UREG = 0009fa7e
(5252)               Write PageReprio[638] = 0
(5254) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5254)               Read Const[103] = 0000000000000001
(5256) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5256)               Read Const[103] = 0000000000000001
(5258) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5258)               Read Const[26] = 0000000000000400
(5258)               Write alu.WR2 = 000000000009fe7f
(5258)               Write cu.Cnt = 180
(5258)               Write PHYSPG = 27f
(5260) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5260)               Read Const[1] = 0000000000000000
(5260)               Write UREG = 0009fe7f
(5260)               Write PageReprio[639] = 0
(5262) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5262)               Read Const[103] = 0000000000000001
(5264) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5264)               Read Const[103] = 0000000000000001
(5266) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5266)               Read Const[26] = 0000000000000400
(5266)               Write alu.WR2 = 00000000000a0280
(5266)               Write cu.Cnt = 17f
(5266)               Write PHYSPG = 280
(5268) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5268)               Read Const[1] = 0000000000000000
(5268)               Write UREG = 000a0280
(5268)               Write PageReprio[640] = 0
(5270) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5270)               Read Const[103] = 0000000000000001
(5272) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5272)               Read Const[103] = 0000000000000001
(5274) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5274)               Read Const[26] = 0000000000000400
(5274)               Write alu.WR2 = 00000000000a0681
(5274)               Write cu.Cnt = 17e
(5274)               Write PHYSPG = 281
(5276) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5276)               Read Const[1] = 0000000000000000
(5276)               Write UREG = 000a0681
(5276)               Write PageReprio[641] = 0
(5278) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5278)               Read Const[103] = 0000000000000001
(5280) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5280)               Read Const[103] = 0000000000000001
(5282) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5282)               Read Const[26] = 0000000000000400
(5282)               Write alu.WR2 = 00000000000a0a82
(5282)               Write cu.Cnt = 17d
(5282)               Write PHYSPG = 282
(5284) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5284)               Read Const[1] = 0000000000000000
(5284)               Write UREG = 000a0a82
(5284)               Write PageReprio[642] = 0
(5286) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5286)               Read Const[103] = 0000000000000001
(5288) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5288)               Read Const[103] = 0000000000000001
(5290) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5290)               Read Const[26] = 0000000000000400
(5290)               Write alu.WR2 = 00000000000a0e83
(5290)               Write cu.Cnt = 17c
(5290)               Write PHYSPG = 283
(5292) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5292)               Read Const[1] = 0000000000000000
(5292)               Write UREG = 000a0e83
(5292)               Write PageReprio[643] = 0
(5294) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5294)               Read Const[103] = 0000000000000001
(5296) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5296)               Read Const[103] = 0000000000000001
(5298) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5298)               Read Const[26] = 0000000000000400
(5298)               Write alu.WR2 = 00000000000a1284
(5298)               Write cu.Cnt = 17b
(5298)               Write PHYSPG = 284
(5300) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5300)               Read Const[1] = 0000000000000000
(5300)               Write UREG = 000a1284
(5300)               Write PageReprio[644] = 0
(5302) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5302)               Read Const[103] = 0000000000000001
(5304) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5304)               Read Const[103] = 0000000000000001
(5306) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5306)               Read Const[26] = 0000000000000400
(5306)               Write alu.WR2 = 00000000000a1685
(5306)               Write cu.Cnt = 17a
(5306)               Write PHYSPG = 285
(5308) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5308)               Read Const[1] = 0000000000000000
(5308)               Write UREG = 000a1685
(5308)               Write PageReprio[645] = 0
(5310) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5310)               Read Const[103] = 0000000000000001
(5312) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5312)               Read Const[103] = 0000000000000001
(5314) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5314)               Read Const[26] = 0000000000000400
(5314)               Write alu.WR2 = 00000000000a1a86
(5314)               Write cu.Cnt = 179
(5314)               Write PHYSPG = 286
(5316) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5316)               Read Const[1] = 0000000000000000
(5316)               Write UREG = 000a1a86
(5316)               Write PageReprio[646] = 0
(5318) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5318)               Read Const[103] = 0000000000000001
(5320) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5320)               Read Const[103] = 0000000000000001
(5322) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5322)               Read Const[26] = 0000000000000400
(5322)               Write alu.WR2 = 00000000000a1e87
(5322)               Write cu.Cnt = 178
(5322)               Write PHYSPG = 287
(5324) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5324)               Read Const[1] = 0000000000000000
(5324)               Write UREG = 000a1e87
(5324)               Write PageReprio[647] = 0
(5326) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5326)               Read Const[103] = 0000000000000001
(5328) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5328)               Read Const[103] = 0000000000000001
(5330) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5330)               Read Const[26] = 0000000000000400
(5330)               Write alu.WR2 = 00000000000a2288
(5330)               Write cu.Cnt = 177
(5330)               Write PHYSPG = 288
(5332) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5332)               Read Const[1] = 0000000000000000
(5332)               Write UREG = 000a2288
(5332)               Write PageReprio[648] = 0
(5334) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5334)               Read Const[103] = 0000000000000001
(5336) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5336)               Read Const[103] = 0000000000000001
(5338) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5338)               Read Const[26] = 0000000000000400
(5338)               Write alu.WR2 = 00000000000a2689
(5338)               Write cu.Cnt = 176
(5338)               Write PHYSPG = 289
(5340) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5340)               Read Const[1] = 0000000000000000
(5340)               Write UREG = 000a2689
(5340)               Write PageReprio[649] = 0
(5342) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5342)               Read Const[103] = 0000000000000001
(5344) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5344)               Read Const[103] = 0000000000000001
(5346) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5346)               Read Const[26] = 0000000000000400
(5346)               Write alu.WR2 = 00000000000a2a8a
(5346)               Write cu.Cnt = 175
(5346)               Write PHYSPG = 28a
(5348) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5348)               Read Const[1] = 0000000000000000
(5348)               Write UREG = 000a2a8a
(5348)               Write PageReprio[650] = 0
(5350) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5350)               Read Const[103] = 0000000000000001
(5352) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5352)               Read Const[103] = 0000000000000001
(5354) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5354)               Read Const[26] = 0000000000000400
(5354)               Write alu.WR2 = 00000000000a2e8b
(5354)               Write cu.Cnt = 174
(5354)               Write PHYSPG = 28b
(5356) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5356)               Read Const[1] = 0000000000000000
(5356)               Write UREG = 000a2e8b
(5356)               Write PageReprio[651] = 0
(5358) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5358)               Read Const[103] = 0000000000000001
(5360) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5360)               Read Const[103] = 0000000000000001
(5362) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5362)               Read Const[26] = 0000000000000400
(5362)               Write alu.WR2 = 00000000000a328c
(5362)               Write cu.Cnt = 173
(5362)               Write PHYSPG = 28c
(5364) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5364)               Read Const[1] = 0000000000000000
(5364)               Write UREG = 000a328c
(5364)               Write PageReprio[652] = 0
(5366) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5366)               Read Const[103] = 0000000000000001
(5368) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5368)               Read Const[103] = 0000000000000001
(5370) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5370)               Read Const[26] = 0000000000000400
(5370)               Write alu.WR2 = 00000000000a368d
(5370)               Write cu.Cnt = 172
(5370)               Write PHYSPG = 28d
(5372) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5372)               Read Const[1] = 0000000000000000
(5372)               Write UREG = 000a368d
(5372)               Write PageReprio[653] = 0
(5374) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5374)               Read Const[103] = 0000000000000001
(5376) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5376)               Read Const[103] = 0000000000000001
(5378) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5378)               Read Const[26] = 0000000000000400
(5378)               Write alu.WR2 = 00000000000a3a8e
(5378)               Write cu.Cnt = 171
(5378)               Write PHYSPG = 28e
(5380) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5380)               Read Const[1] = 0000000000000000
(5380)               Write UREG = 000a3a8e
(5380)               Write PageReprio[654] = 0
(5382) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5382)               Read Const[103] = 0000000000000001
(5384) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5384)               Read Const[103] = 0000000000000001
(5386) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5386)               Read Const[26] = 0000000000000400
(5386)               Write alu.WR2 = 00000000000a3e8f
(5386)               Write cu.Cnt = 170
(5386)               Write PHYSPG = 28f
(5388) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5388)               Read Const[1] = 0000000000000000
(5388)               Write UREG = 000a3e8f
(5388)               Write PageReprio[655] = 0
(5390) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5390)               Read Const[103] = 0000000000000001
(5392) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5392)               Read Const[103] = 0000000000000001
(5394) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5394)               Read Const[26] = 0000000000000400
(5394)               Write alu.WR2 = 00000000000a4290
(5394)               Write cu.Cnt = 16f
(5394)               Write PHYSPG = 290
(5396) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5396)               Read Const[1] = 0000000000000000
(5396)               Write UREG = 000a4290
(5396)               Write PageReprio[656] = 0
(5398) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5398)               Read Const[103] = 0000000000000001
(5400) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5400)               Read Const[103] = 0000000000000001
(5402) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5402)               Read Const[26] = 0000000000000400
(5402)               Write alu.WR2 = 00000000000a4691
(5402)               Write cu.Cnt = 16e
(5402)               Write PHYSPG = 291
(5404) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5404)               Read Const[1] = 0000000000000000
(5404)               Write UREG = 000a4691
(5404)               Write PageReprio[657] = 0
(5406) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5406)               Read Const[103] = 0000000000000001
(5408) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5408)               Read Const[103] = 0000000000000001
(5410) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5410)               Read Const[26] = 0000000000000400
(5410)               Write alu.WR2 = 00000000000a4a92
(5410)               Write cu.Cnt = 16d
(5410)               Write PHYSPG = 292
(5412) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5412)               Read Const[1] = 0000000000000000
(5412)               Write UREG = 000a4a92
(5412)               Write PageReprio[658] = 0
(5414) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5414)               Read Const[103] = 0000000000000001
(5416) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5416)               Read Const[103] = 0000000000000001
(5418) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5418)               Read Const[26] = 0000000000000400
(5418)               Write alu.WR2 = 00000000000a4e93
(5418)               Write cu.Cnt = 16c
(5418)               Write PHYSPG = 293
(5420) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5420)               Read Const[1] = 0000000000000000
(5420)               Write UREG = 000a4e93
(5420)               Write PageReprio[659] = 0
(5422) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5422)               Read Const[103] = 0000000000000001
(5424) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5424)               Read Const[103] = 0000000000000001
(5426) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5426)               Read Const[26] = 0000000000000400
(5426)               Write alu.WR2 = 00000000000a5294
(5426)               Write cu.Cnt = 16b
(5426)               Write PHYSPG = 294
(5428) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5428)               Read Const[1] = 0000000000000000
(5428)               Write UREG = 000a5294
(5428)               Write PageReprio[660] = 0
(5430) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5430)               Read Const[103] = 0000000000000001
(5432) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5432)               Read Const[103] = 0000000000000001
(5434) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5434)               Read Const[26] = 0000000000000400
(5434)               Write alu.WR2 = 00000000000a5695
(5434)               Write cu.Cnt = 16a
(5434)               Write PHYSPG = 295
(5436) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5436)               Read Const[1] = 0000000000000000
(5436)               Write UREG = 000a5695
(5436)               Write PageReprio[661] = 0
(5438) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5438)               Read Const[103] = 0000000000000001
(5440) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5440)               Read Const[103] = 0000000000000001
(5442) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5442)               Read Const[26] = 0000000000000400
(5442)               Write alu.WR2 = 00000000000a5a96
(5442)               Write cu.Cnt = 169
(5442)               Write PHYSPG = 296
(5444) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5444)               Read Const[1] = 0000000000000000
(5444)               Write UREG = 000a5a96
(5444)               Write PageReprio[662] = 0
(5446) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5446)               Read Const[103] = 0000000000000001
(5448) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5448)               Read Const[103] = 0000000000000001
(5450) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5450)               Read Const[26] = 0000000000000400
(5450)               Write alu.WR2 = 00000000000a5e97
(5450)               Write cu.Cnt = 168
(5450)               Write PHYSPG = 297
(5452) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5452)               Read Const[1] = 0000000000000000
(5452)               Write UREG = 000a5e97
(5452)               Write PageReprio[663] = 0
(5454) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5454)               Read Const[103] = 0000000000000001
(5456) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5456)               Read Const[103] = 0000000000000001
(5458) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5458)               Read Const[26] = 0000000000000400
(5458)               Write alu.WR2 = 00000000000a6298
(5458)               Write cu.Cnt = 167
(5458)               Write PHYSPG = 298
(5460) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5460)               Read Const[1] = 0000000000000000
(5460)               Write UREG = 000a6298
(5460)               Write PageReprio[664] = 0
(5462) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5462)               Read Const[103] = 0000000000000001
(5464) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5464)               Read Const[103] = 0000000000000001
(5466) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5466)               Read Const[26] = 0000000000000400
(5466)               Write alu.WR2 = 00000000000a6699
(5466)               Write cu.Cnt = 166
(5466)               Write PHYSPG = 299
(5468) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5468)               Read Const[1] = 0000000000000000
(5468)               Write UREG = 000a6699
(5468)               Write PageReprio[665] = 0
(5470) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5470)               Read Const[103] = 0000000000000001
(5472) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5472)               Read Const[103] = 0000000000000001
(5474) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5474)               Read Const[26] = 0000000000000400
(5474)               Write alu.WR2 = 00000000000a6a9a
(5474)               Write cu.Cnt = 165
(5474)               Write PHYSPG = 29a
(5476) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5476)               Read Const[1] = 0000000000000000
(5476)               Write UREG = 000a6a9a
(5476)               Write PageReprio[666] = 0
(5478) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5478)               Read Const[103] = 0000000000000001
(5480) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5480)               Read Const[103] = 0000000000000001
(5482) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5482)               Read Const[26] = 0000000000000400
(5482)               Write alu.WR2 = 00000000000a6e9b
(5482)               Write cu.Cnt = 164
(5482)               Write PHYSPG = 29b
(5484) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5484)               Read Const[1] = 0000000000000000
(5484)               Write UREG = 000a6e9b
(5484)               Write PageReprio[667] = 0
(5486) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5486)               Read Const[103] = 0000000000000001
(5488) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5488)               Read Const[103] = 0000000000000001
(5490) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5490)               Read Const[26] = 0000000000000400
(5490)               Write alu.WR2 = 00000000000a729c
(5490)               Write cu.Cnt = 163
(5490)               Write PHYSPG = 29c
(5492) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5492)               Read Const[1] = 0000000000000000
(5492)               Write UREG = 000a729c
(5492)               Write PageReprio[668] = 0
(5494) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5494)               Read Const[103] = 0000000000000001
(5496) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5496)               Read Const[103] = 0000000000000001
(5498) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5498)               Read Const[26] = 0000000000000400
(5498)               Write alu.WR2 = 00000000000a769d
(5498)               Write cu.Cnt = 162
(5498)               Write PHYSPG = 29d
(5500) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5500)               Read Const[1] = 0000000000000000
(5500)               Write UREG = 000a769d
(5500)               Write PageReprio[669] = 0
(5502) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5502)               Read Const[103] = 0000000000000001
(5504) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5504)               Read Const[103] = 0000000000000001
(5506) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5506)               Read Const[26] = 0000000000000400
(5506)               Write alu.WR2 = 00000000000a7a9e
(5506)               Write cu.Cnt = 161
(5506)               Write PHYSPG = 29e
(5508) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5508)               Read Const[1] = 0000000000000000
(5508)               Write UREG = 000a7a9e
(5508)               Write PageReprio[670] = 0
(5510) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5510)               Read Const[103] = 0000000000000001
(5512) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5512)               Read Const[103] = 0000000000000001
(5514) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5514)               Read Const[26] = 0000000000000400
(5514)               Write alu.WR2 = 00000000000a7e9f
(5514)               Write cu.Cnt = 160
(5514)               Write PHYSPG = 29f
(5516) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5516)               Read Const[1] = 0000000000000000
(5516)               Write UREG = 000a7e9f
(5516)               Write PageReprio[671] = 0
(5518) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5518)               Read Const[103] = 0000000000000001
(5520) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5520)               Read Const[103] = 0000000000000001
(5522) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5522)               Read Const[26] = 0000000000000400
(5522)               Write alu.WR2 = 00000000000a82a0
(5522)               Write cu.Cnt = 15f
(5522)               Write PHYSPG = 2a0
(5524) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5524)               Read Const[1] = 0000000000000000
(5524)               Write UREG = 000a82a0
(5524)               Write PageReprio[672] = 0
(5526) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5526)               Read Const[103] = 0000000000000001
(5528) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5528)               Read Const[103] = 0000000000000001
(5530) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5530)               Read Const[26] = 0000000000000400
(5530)               Write alu.WR2 = 00000000000a86a1
(5530)               Write cu.Cnt = 15e
(5530)               Write PHYSPG = 2a1
(5532) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5532)               Read Const[1] = 0000000000000000
(5532)               Write UREG = 000a86a1
(5532)               Write PageReprio[673] = 0
(5534) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5534)               Read Const[103] = 0000000000000001
(5536) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5536)               Read Const[103] = 0000000000000001
(5538) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5538)               Read Const[26] = 0000000000000400
(5538)               Write alu.WR2 = 00000000000a8aa2
(5538)               Write cu.Cnt = 15d
(5538)               Write PHYSPG = 2a2
(5540) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5540)               Read Const[1] = 0000000000000000
(5540)               Write UREG = 000a8aa2
(5540)               Write PageReprio[674] = 0
(5542) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5542)               Read Const[103] = 0000000000000001
(5544) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5544)               Read Const[103] = 0000000000000001
(5546) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5546)               Read Const[26] = 0000000000000400
(5546)               Write alu.WR2 = 00000000000a8ea3
(5546)               Write cu.Cnt = 15c
(5546)               Write PHYSPG = 2a3
(5548) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5548)               Read Const[1] = 0000000000000000
(5548)               Write UREG = 000a8ea3
(5548)               Write PageReprio[675] = 0
(5550) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5550)               Read Const[103] = 0000000000000001
(5552) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5552)               Read Const[103] = 0000000000000001
(5554) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5554)               Read Const[26] = 0000000000000400
(5554)               Write alu.WR2 = 00000000000a92a4
(5554)               Write cu.Cnt = 15b
(5554)               Write PHYSPG = 2a4
(5556) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5556)               Read Const[1] = 0000000000000000
(5556)               Write UREG = 000a92a4
(5556)               Write PageReprio[676] = 0
(5558) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5558)               Read Const[103] = 0000000000000001
(5560) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5560)               Read Const[103] = 0000000000000001
(5562) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5562)               Read Const[26] = 0000000000000400
(5562)               Write alu.WR2 = 00000000000a96a5
(5562)               Write cu.Cnt = 15a
(5562)               Write PHYSPG = 2a5
(5564) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5564)               Read Const[1] = 0000000000000000
(5564)               Write UREG = 000a96a5
(5564)               Write PageReprio[677] = 0
(5566) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5566)               Read Const[103] = 0000000000000001
(5568) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5568)               Read Const[103] = 0000000000000001
(5570) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5570)               Read Const[26] = 0000000000000400
(5570)               Write alu.WR2 = 00000000000a9aa6
(5570)               Write cu.Cnt = 159
(5570)               Write PHYSPG = 2a6
(5572) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5572)               Read Const[1] = 0000000000000000
(5572)               Write UREG = 000a9aa6
(5572)               Write PageReprio[678] = 0
(5574) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5574)               Read Const[103] = 0000000000000001
(5576) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5576)               Read Const[103] = 0000000000000001
(5578) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5578)               Read Const[26] = 0000000000000400
(5578)               Write alu.WR2 = 00000000000a9ea7
(5578)               Write cu.Cnt = 158
(5578)               Write PHYSPG = 2a7
(5580) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5580)               Read Const[1] = 0000000000000000
(5580)               Write UREG = 000a9ea7
(5580)               Write PageReprio[679] = 0
(5582) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5582)               Read Const[103] = 0000000000000001
(5584) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5584)               Read Const[103] = 0000000000000001
(5586) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5586)               Read Const[26] = 0000000000000400
(5586)               Write alu.WR2 = 00000000000aa2a8
(5586)               Write cu.Cnt = 157
(5586)               Write PHYSPG = 2a8
(5588) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5588)               Read Const[1] = 0000000000000000
(5588)               Write UREG = 000aa2a8
(5588)               Write PageReprio[680] = 0
(5590) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5590)               Read Const[103] = 0000000000000001
(5592) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5592)               Read Const[103] = 0000000000000001
(5594) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5594)               Read Const[26] = 0000000000000400
(5594)               Write alu.WR2 = 00000000000aa6a9
(5594)               Write cu.Cnt = 156
(5594)               Write PHYSPG = 2a9
(5596) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5596)               Read Const[1] = 0000000000000000
(5596)               Write UREG = 000aa6a9
(5596)               Write PageReprio[681] = 0
(5598) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5598)               Read Const[103] = 0000000000000001
(5600) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5600)               Read Const[103] = 0000000000000001
(5602) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5602)               Read Const[26] = 0000000000000400
(5602)               Write alu.WR2 = 00000000000aaaaa
(5602)               Write cu.Cnt = 155
(5602)               Write PHYSPG = 2aa
(5604) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5604)               Read Const[1] = 0000000000000000
(5604)               Write UREG = 000aaaaa
(5604)               Write PageReprio[682] = 0
(5606) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5606)               Read Const[103] = 0000000000000001
(5608) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5608)               Read Const[103] = 0000000000000001
(5610) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5610)               Read Const[26] = 0000000000000400
(5610)               Write alu.WR2 = 00000000000aaeab
(5610)               Write cu.Cnt = 154
(5610)               Write PHYSPG = 2ab
(5612) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5612)               Read Const[1] = 0000000000000000
(5612)               Write UREG = 000aaeab
(5612)               Write PageReprio[683] = 0
(5614) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5614)               Read Const[103] = 0000000000000001
(5616) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5616)               Read Const[103] = 0000000000000001
(5618) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5618)               Read Const[26] = 0000000000000400
(5618)               Write alu.WR2 = 00000000000ab2ac
(5618)               Write cu.Cnt = 153
(5618)               Write PHYSPG = 2ac
(5620) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5620)               Read Const[1] = 0000000000000000
(5620)               Write UREG = 000ab2ac
(5620)               Write PageReprio[684] = 0
(5622) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5622)               Read Const[103] = 0000000000000001
(5624) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5624)               Read Const[103] = 0000000000000001
(5626) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5626)               Read Const[26] = 0000000000000400
(5626)               Write alu.WR2 = 00000000000ab6ad
(5626)               Write cu.Cnt = 152
(5626)               Write PHYSPG = 2ad
(5628) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5628)               Read Const[1] = 0000000000000000
(5628)               Write UREG = 000ab6ad
(5628)               Write PageReprio[685] = 0
(5630) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5630)               Read Const[103] = 0000000000000001
(5632) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5632)               Read Const[103] = 0000000000000001
(5634) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5634)               Read Const[26] = 0000000000000400
(5634)               Write alu.WR2 = 00000000000abaae
(5634)               Write cu.Cnt = 151
(5634)               Write PHYSPG = 2ae
(5636) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5636)               Read Const[1] = 0000000000000000
(5636)               Write UREG = 000abaae
(5636)               Write PageReprio[686] = 0
(5638) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5638)               Read Const[103] = 0000000000000001
(5640) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5640)               Read Const[103] = 0000000000000001
(5642) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5642)               Read Const[26] = 0000000000000400
(5642)               Write alu.WR2 = 00000000000abeaf
(5642)               Write cu.Cnt = 150
(5642)               Write PHYSPG = 2af
(5644) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5644)               Read Const[1] = 0000000000000000
(5644)               Write UREG = 000abeaf
(5644)               Write PageReprio[687] = 0
(5646) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5646)               Read Const[103] = 0000000000000001
(5648) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5648)               Read Const[103] = 0000000000000001
(5650) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5650)               Read Const[26] = 0000000000000400
(5650)               Write alu.WR2 = 00000000000ac2b0
(5650)               Write cu.Cnt = 14f
(5650)               Write PHYSPG = 2b0
(5652) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5652)               Read Const[1] = 0000000000000000
(5652)               Write UREG = 000ac2b0
(5652)               Write PageReprio[688] = 0
(5654) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5654)               Read Const[103] = 0000000000000001
(5656) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5656)               Read Const[103] = 0000000000000001
(5658) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5658)               Read Const[26] = 0000000000000400
(5658)               Write alu.WR2 = 00000000000ac6b1
(5658)               Write cu.Cnt = 14e
(5658)               Write PHYSPG = 2b1
(5660) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5660)               Read Const[1] = 0000000000000000
(5660)               Write UREG = 000ac6b1
(5660)               Write PageReprio[689] = 0
(5662) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5662)               Read Const[103] = 0000000000000001
(5664) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5664)               Read Const[103] = 0000000000000001
(5666) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5666)               Read Const[26] = 0000000000000400
(5666)               Write alu.WR2 = 00000000000acab2
(5666)               Write cu.Cnt = 14d
(5666)               Write PHYSPG = 2b2
(5668) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5668)               Read Const[1] = 0000000000000000
(5668)               Write UREG = 000acab2
(5668)               Write PageReprio[690] = 0
(5670) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5670)               Read Const[103] = 0000000000000001
(5672) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5672)               Read Const[103] = 0000000000000001
(5674) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5674)               Read Const[26] = 0000000000000400
(5674)               Write alu.WR2 = 00000000000aceb3
(5674)               Write cu.Cnt = 14c
(5674)               Write PHYSPG = 2b3
(5676) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5676)               Read Const[1] = 0000000000000000
(5676)               Write UREG = 000aceb3
(5676)               Write PageReprio[691] = 0
(5678) 654: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM0 WRY
(5678)               Read Const[103] = 0000000000000001
(5680) 655: cont 067 ALU alus=DZ dsrc=PROM ydev=STOPM1 WRY
(5680)               Read Const[103] = 0000000000000001
(5682) 656: rfct 01a ALU alus=DA ra=WR2 alud=B rb=WR2 ci=CI1 dsrc=PROM ydst=PHYSPG
(5682)               Read Const[26] = 0000000000000400
(5682)               Write alu.WR2 = 00000000000ad2b4
(5682)               Write cu.Cnt = 14b
(5682)               Write PHYSPG = 2b4
(5684) 653: cont 001 ALU alus=ZA ra=WR2 dsrc=PROM ydst=ADRREG ddev=MODB WRD
(5684)            