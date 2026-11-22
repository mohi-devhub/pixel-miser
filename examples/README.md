# Saved rollouts

These 16 deterministic model responses come from eight locked test icons. For each case below, the export takes the first unused matching icon in manifest order. The selection illustrates outcomes and includes deliberate failure cases.

Images show the target, prompted base, and SFT from left to right. If the parser rejects a program, the renderer returns a blank canvas. The response files preserve the original saved text. Fidelity is the fraction of exactly matching pixels.

## Both faithful, new instance

`instances-spaceship-3729000`

![Target, prompted base, and SFT](rollouts/instances-spaceship-3729000.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.9931640625 | 6 | 2216 | Faithful | [Text](rollouts/instances-spaceship-3729000-base.txt) |
| SFT | 0.982421875 | 5 | 63 | Faithful | [Text](rollouts/instances-spaceship-3729000-sft.txt) |

<details>
<summary>Prompted base command block</summary>

```pixel
rect 11 3 6 3 purple
rect 9 6 10 16 purple
rect 5 13 19 7 purple
rect 11 9 6 6 blue
rect 10 22 4 2 orange
rect 15 22 3 2 yellow
```

</details>

<details>
<summary>SFT command block</summary>

```pixel
rect 9 6 10 16 purple
rect 5 13 19 7 purple
rect 11 9 6 6 blue
rect 10 21 4 3 orange
rect 15 21 3 3 yellow
```

</details>

## Both faithful, new palette and position

`palettes_positions-robot-4729002`

![Target, prompted base, and SFT](rollouts/palettes_positions-robot-4729002.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 1.0 | 8 | 2580 | Faithful | [Text](rollouts/palettes_positions-robot-4729002-base.txt) |
| SFT | 1.0 | 8 | 96 | Faithful | [Text](rollouts/palettes_positions-robot-4729002-sft.txt) |

<details>
<summary>Prompted base command block</summary>

```pixel
rect 10 11 21 18 green
rect 13 13 15 10 white
rect 20 9 2 2 yellow
rect 18 18 2 2 black
rect 21 18 2 2 black
rect 18 22 5 2 yellow
rect 12 29 5 3 black
rect 24 29 5 3 black
```

</details>

<details>
<summary>SFT command block</summary>

```pixel
rect 10 11 21 18 green
rect 13 13 15 10 white
rect 18 18 2 2 black
rect 21 18 2 2 black
rect 18 22 5 2 yellow
rect 12 29 5 3 black
rect 24 29 5 3 black
rect 20 9 2 2 yellow
```

</details>

## Both faithful, held-out family

`families-cactus-5729001`

![Target, prompted base, and SFT](rollouts/families-cactus-5729001.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.9990234375 | 7 | 2038 | Faithful | [Text](rollouts/families-cactus-5729001-base.txt) |
| SFT | 0.98828125 | 5 | 63 | Faithful | [Text](rollouts/families-cactus-5729001-sft.txt) |

<details>
<summary>Prompted base command block</summary>

```pixel
rect 10 5 9 18 green
rect 4 8 5 10 green
rect 9 13 1 5 green
rect 20 11 5 11 green
rect 19 16 1 6 green
rect 8 23 13 5 orange
rect 12 7 1 13 yellow
```

</details>

<details>
<summary>SFT command block</summary>

```pixel
rect 10 5 9 18 green
rect 4 8 5 10 green
rect 19 11 6 11 green
rect 8 23 13 5 orange
line 12 7 12 20 yellow
```

</details>

## Base truncation, faithful SFT

`instances-robot-3729009`

![Target, prompted base, and SFT](rollouts/instances-robot-3729009.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.0 | — | 4096 | Truncated (expected one closed pixel fence) | [Text](rollouts/instances-robot-3729009-base.txt) |
| SFT | 1.0 | 8 | 96 | Faithful | [Text](rollouts/instances-robot-3729009-sft.txt) |

<details>
<summary>SFT command block</summary>

```pixel
rect 4 6 21 19 green
rect 7 8 15 8 white
rect 9 12 2 2 black
rect 18 12 2 2 black
rect 9 18 11 4 yellow
rect 6 25 5 3 black
rect 18 25 5 3 black
rect 14 4 4 2 yellow
```

</details>

## Faithful base, SFT parse failure

`families-cactus-5729005`

![Target, prompted base, and SFT](rollouts/families-cactus-5729005.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.998046875 | 7 | 2426 | Faithful | [Text](rollouts/families-cactus-5729005-base.txt) |
| SFT | 0.0 | — | 89 | colour or integer | [Text](rollouts/families-cactus-5729005-sft.txt) |

<details>
<summary>Prompted base command block</summary>

```pixel
rect 11 3 9 21 green
rect 4 6 5 10 green
rect 4 11 8 5 green
rect 22 9 5 10 green
rect 20 14 7 6 green
rect 9 24 13 5 orange
rect 13 7 1 14 yellow
```

</details>

<details>
<summary>SFT command block</summary>

```pixel
rect 11 3 9 21 green
rect 4 6 5 10 green
rect 9 10 2 3 green
rect 20 9 7 11 green
rect 20 12 2 3 green
rect 9 24 13 5 orange
line 13.5 7 13.5 20 yellow
```

</details>

## SFT below the fidelity threshold, new palette and position

`palettes_positions-mushroom-4729001`

![Target, prompted base, and SFT](rollouts/palettes_positions-mushroom-4729001.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.0 | — | 4096 | Truncated (expected one closed pixel fence) | [Text](rollouts/palettes_positions-mushroom-4729001-base.txt) |
| SFT | 0.9443359375 | 7 | 77 | Below fidelity threshold | [Text](rollouts/palettes_positions-mushroom-4729001-sft.txt) |

<details>
<summary>SFT command block</summary>

```pixel
rect 17 10 8 12 white
rect 11 3 20 10 blue
rect 14 5 3 2 white
rect 25 4 3 2 white
rect 21 8 2 2 white
px 19 18 black
px 23 18 black
```

</details>

## SFT below the fidelity threshold, held-out family

`families-duck-5729000`

![Target, prompted base, and SFT](rollouts/families-duck-5729000.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.0 | — | 4096 | Truncated (expected one closed pixel fence) | [Text](rollouts/families-duck-5729000-base.txt) |
| SFT | 0.9287109375 | 5 | 55 | Below fidelity threshold | [Text](rollouts/families-duck-5729000-sft.txt) |

<details>
<summary>SFT command block</summary>

```pixel
circle 15 17 10 yellow
circle 21 12 6 yellow
rect 24 11 5 3 orange
rect 6 16 8 4 orange
px 22 9 black
```

</details>

## Base parseable but below the fidelity threshold

`instances-robot-3729022`

![Target, prompted base, and SFT](rollouts/instances-robot-3729022.png)

| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |
| --- | ---: | ---: | ---: | --- | --- |
| Prompted base | 0.947265625 | 8 | 1568 | Below fidelity threshold | [Text](rollouts/instances-robot-3729022-base.txt) |
| SFT | 1.0 | 8 | 96 | Faithful | [Text](rollouts/instances-robot-3729022-sft.txt) |

<details>
<summary>Prompted base command block</summary>

```pixel
rect 5 5 20 19 red
rect 15 3 2 2 yellow
rect 8 7 14 12 white
rect 11 11 2 2 black
rect 17 11 2 2 black
rect 11 17 8 2 yellow
rect 7 24 5 3 black
rect 18 24 5 3 black
```

</details>

<details>
<summary>SFT command block</summary>

```pixel
rect 5 5 20 19 red
rect 8 7 14 7 white
rect 11 11 2 2 black
rect 17 11 2 2 black
rect 11 17 8 2 yellow
rect 7 24 5 3 black
rect 18 24 5 3 black
rect 15 3 2 2 yellow
```

</details>
