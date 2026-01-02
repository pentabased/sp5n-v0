# sp5n

a tool for streaming a thread of pentabased key input to a lab

## inputs

- cant : {enter} meta > {-} nope : undo last input
- swerve : {left-shift} manipulate needle position
- yank : {right-shift} yank between needle and stack
- loop : {space} spin new loop
- bloom : {-} spin new petal into current loop

## structure

- script : document root linking a series of child loops of the same scale
- canto : {loop} a series of fits portraying a slice of the world
- fit : {loop} a series of verses tracing a narrative arc
- verse : {loop} a series of phrases developing a theme
- phrase : {loop} a series of neems evoking a thought
- neem : {loop} a series of glyphs encoding a phonetic structure
- petal : individual glyph

## bends

each bend encodes a single input in a thread

streams of bends are gathered into skeins of 1-32 bends

each skein can be stored in a 40 byte block with any empty space at the end padded with null `--` bends

skeins are referenced by screeds to make the history of a document transparent

### loop

- text
- book
- chapter
- verse
- bar
- neem
- note

## swerve

- grow
- shrink
- forward
- back
- scoop-forward
- scoop-back

### yank

- `#` cut-null : cut loop at needle to null (delete)
- `x` cut-push : cut loop at needle to top of stack and push stack down
- `c` copy-push : copy loop at needle and push copy to top of stack
- `v` paste-dupe : paste loop at top of stack to current location of needle
- `8` bracket : create bracket at needle and push link to top of stack

### cant

- `-` nope : undo last input
- `#` thump : no-op to add to skein to avoid hash collisions

## petal scheme `petµ7-ck5ym`

scheme to represent base 32 data using a visually distinct subset of utf-8

corresponding key input scheme uses 4 chord keys together with 32 glyph keys which all fit within the middle 3 rows of a standard keyboard except for the space key

```
-*234?a8c6efGh5jk7mN0pQr$tµvwxy#
00000000000000001111111111111111
0123456789abcdef0123456789abcdef
```

### petals `petµ7#`

```
0x00 : - : `[{` : [beat]
0x01 : * : `;:` : [belonging | addressing]
0x02 : 2 : `'"` : TH
0x03 : 3 : `,<` : DH
0x04 : 4 : `.>` : ER
0x05 : ? : `/?` : NG
0x06 : a : `aA` : AE
0x07 : 8 : `bB` : B
0x08 : c : `cC` : S
0x09 : 6 : `dD` : D
0x0a : e : `eE` : EH
0x0b : f : `fF` : F
0x0c : G : `gG` : G
0x0d : h : `hH` : H
0x0e : 5 : `iI` : IH
0x0f : j : `jJ` : JH
0x10 : k : `kK` : K
0x11 : 7 : `lL` : L
0x12 : m : `mM` : M
0x13 : N : `nN` : N
0x14 : 0 : `oO` : OW
0x15 : p : `pP` : P
0x16 : Q : `qQ` : CH
0x17 : r : `rR` : R
0x18 : $ : `sS` : ZH
0x19 : t : `tT` : T
0x1a : µ : `uU` : AH
0x1b : v : `vV` : V
0x1c : w : `wW` : W
0x1d : x : `xX` : SH
0x1e : y : `yY` : Y
0x1f : # : `zZ` : Z
```

### phonemes `f0N5ym#`

```
        (beat)             | -
 '      can't              | *
AA      odd     AA D       | ah
AE      at      AE T       | a
AH      hut     HH AH T    | µ
AO      ought   AO T       | aw
AW      cow     K AW       | 0w
AY      hide    HH AY D    | ay
UH      hood    HH UH D    | µh
UW      two     T UW       | ew
OW      oat     OW T       | 0
OY      toy     T OY       | 0y
EH      Ed      EH D       | e
EY      ate     EY T       | ey
IH      it      IH T       | 5
IY      eat     IY T       | 5y
ER      hurt    HH ER T    | 4
NG      ping    P IH NG    | ?
B       be      B IY       | 8
CH      cheese  CH IY Z    | Q
D       dee     D IY       | 6
DH      thee    DH IY      | 3
F       fee     F IY       | f
G       green   G R IY N   | G
HH      he      HH IY      | h
JH      gee     JH IY      | j
K       key     K IY       | k
L       lee     L IY       | 7
M       me      M IY       | m
N       knee    N IY       | N
P       pee     P IY       | p
R       read    R IY D     | r
S       sea     S IY       | c
SH      she     SH IY      | x
T       tea     T IY       | t
TH      theta   TH EY T AH | 2
V       vee     V IY       | v
W       we      W IY       | w
Y       yield   Y IY L D   | y
Z       zee     Z IY       | #
ZH      seizure S IY ZH ER | $
```
