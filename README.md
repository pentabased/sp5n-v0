# sp5n

a tool for streaming pentabased key input thread to a lab

## inputs

- swerve : {left-shift} navigate needle position
- yank : {right-shift} yank between needle and stack
- knot : {space} spin new knot
- nope : {enter} undo last input
- bloom : (default) spin new petal into current knot

## structure

- text : document root
- book
- chapter
- verse
- bar
- neem
- petal

```
({title)} (dex :) `book
  (<header)> (dex :) `chapter
    ([slug)] (dex :) `verse
      | (dex :) neem neem-neem neem `bar
      | (dex :) neem neem neem-neem `bar
    ([slug)] (dex :) `verse
      | (dex :) neem neem-neem neem `bar
      | (dex :) neem neem neem-neem `bar
```

## knots

### spin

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

`-` > `*` : cut
- `-` : cut-null : cut knot at needle to null (delete)
- `*` : (default) cut-push : cut to top of stack and push stack down

`4` > {} : copy
- `4` : copy-push : copy knot at needle and push copy to top of stack
`8` > `G` : bracket : create bracket at needle and push link to top of stack

### nope

## petals `petah7z`

```
00 : - : [beat]
01 : * : [belonging | addressing]
02 : 2 : TH
03 : 3 : D
04 : 4 : ER
05 : 5 : IH
06 : 6 : DH
07 : 7 : L
08 : 8 : B
09 : ? : AH
10 : a : AE
11 : x : SH
12 : c : S
13 : $ : ZH
14 : e : EH
15 : f : F
16 : G : G
17 : h : H
18 : y : Y
19 : j : JH
20 : k : K
21 : & : NG
22 : m : M
23 : N : N
24 : 0 : OW
25 : p : P
26 : Q : CH
27 : r : R
28 : t : T
29 : v : V
30 : w : W
31 : z : Z
```
