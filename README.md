# Long magnetic periods in a ring of reciprocal hysterons

How long can a subharmonic response last in units of drive cycles per site? We ask for the limsup of the largest eventual least period of the upper-reversal magnetization divided by ring length. See the [research note](proof.pdf) for the model and proposed bounds of 1/2 and 2. The coefficient remains open.

![The upper-reversal counts range from 25 to 33 on a 33-site ring](ring.png)

## Reproduction

Run from this directory with Python 3.12 (tested on 3.12.3). The checks require only the standard library.

```sh
sh run.sh > result.txt
diff -u output.txt result.txt
python3 -B ring.py make 9 > nine.json
python3 -B ring.py nine.json
python3 -B saturation.py nine.json
```

- [cells.json](cells.json) contains the nominal offsets and edges before tie splitting. [local.py](local.py) checks the two encoded sweeps against every five-cell window. The separate first-rise calculation is in [saturation.py](saturation.py).
- [sample.json](sample.json) is the generic 33-site example. A test file must have exactly the same keys. The three parameter arrays hold integers in cyclic order, with right giving each edge to the next site. Offsets down use complemented bits. Supply an equal-length binary start at the lower extreme and a positive integer period. All parameters share a scale.
- [ring.py](ring.py) checks the first full-state return from that explicit start. The sample encodes eight zero bits, hence eight physical ones. [saturation.py](saturation.py) validates the input format but resets all physical sites to zero and computes its own periods, ignoring the claimed period and the explicit start. It prints upper counts until the first repeat of a lower state, excluding the repeated lower state's next sweep. Check the count period on the recurrent part. The sample's lower transient is one.
- [winding.py](winding.py) reconstructs signed paths on six orbits. [checks.py](checks.py) runs exhaustive small examples and rejection tests. [physical.py](physical.py) independently uses the physical field at both reversals. Arbitrary input may require exponential work or storage.
- Optional graphics and typesetting use NumPy, Matplotlib and TeX Live with newtx. Run `python3 -B figure.py` followed by `latexmk -pdf proof.tex`.

See the [audit](audit.md), [development record](log.md) and [selected excerpts](actions.jsonl).

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, checks, programming, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
