# sp5n

a tool for streaming pentabased key input

## inputs

- grow : {left-shift} zoom needle to larger node >> pop up to tracks
- shrink : {right-shift} focus needle to smaller node >> delete last glyph in neem
- spin : {space} switch to input mode >> spit new node of current scale
- swerve : {control} switch to navigation mode >> yank between needle and stack

## structure

- text : document root
- book
- chapter
- verse
- bar
- neem
- glyph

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
