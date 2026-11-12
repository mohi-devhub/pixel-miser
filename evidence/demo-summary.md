<!-- Purpose: Register demo values, seeded GIF selection, and exact final-frame verification. -->
<!-- Scope: machine-readable evidence; null means unmeasured. -->
```json
{
  "at": "2026-11-12T20:56:20.726079+00:00",
  "icons": 100,
  "models": [
    "sft"
  ],
  "gif_selection_seed": 1729,
  "selection_rule": "one seeded icon each from instances, palettes/positions, duck, and cactus; no output-based selection",
  "gifs": [
    {
      "path": "demo/gifs/instances-house-3729051.gif",
      "frames": 9,
      "width": 960,
      "height": 450,
      "bytes": 150837,
      "final_art_matches_numpy": true
    },
    {
      "path": "demo/gifs/palettes_positions-spaceship-4729000.gif",
      "frames": 7,
      "width": 960,
      "height": 450,
      "bytes": 119156,
      "final_art_matches_numpy": true
    },
    {
      "path": "demo/gifs/families-duck-5729010.gif",
      "frames": 7,
      "width": 960,
      "height": 450,
      "bytes": 115841,
      "final_art_matches_numpy": true
    },
    {
      "path": "demo/gifs/families-cactus-5729005.gif",
      "frames": 8,
      "width": 960,
      "height": 450,
      "bytes": 136167,
      "final_art_matches_numpy": true
    }
  ],
  "raster_final_frames_match_numpy": true,
  "per_icon": [
    {
      "id": "instances-spaceship-3729000",
      "reference_commands": 6,
      "base": {
        "F": 0.9931640625,
        "commands": 6,
        "output_tokens": 2216,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.982421875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729008",
      "reference_commands": 8,
      "base": {
        "F": 0.9970703125,
        "commands": 8,
        "output_tokens": 2388,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729009",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729010",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729013",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729014",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.986328125,
          "commands": 6,
          "output_tokens": 68,
          "finished": true
        }
      }
    },
    {
      "id": "instances-spaceship-3729015",
      "reference_commands": 6,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 1826,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729021",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1857,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729022",
      "reference_commands": 8,
      "base": {
        "F": 0.947265625,
        "commands": 8,
        "output_tokens": 1568,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729025",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729026",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729027",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 6,
          "output_tokens": 68,
          "finished": true
        }
      }
    },
    {
      "id": "instances-spaceship-3729028",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729032",
      "reference_commands": 8,
      "base": {
        "F": 0.5703125,
        "commands": 2,
        "output_tokens": 631,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729033",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1273,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9853515625,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729034",
      "reference_commands": 8,
      "base": {
        "F": 0.9951171875,
        "commands": 8,
        "output_tokens": 1979,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729035",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729037",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9921875,
          "commands": 6,
          "output_tokens": 68,
          "finished": true
        }
      }
    },
    {
      "id": "instances-spaceship-3729038",
      "reference_commands": 6,
      "base": {
        "F": 0.9873046875,
        "commands": 6,
        "output_tokens": 2695,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9970703125,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729041",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 2007,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729042",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1464,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729044",
      "reference_commands": 8,
      "base": {
        "F": 0.953125,
        "commands": 8,
        "output_tokens": 1481,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729045",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729046",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "instances-spaceship-3729047",
      "reference_commands": 6,
      "base": {
        "F": 0.9833984375,
        "commands": 7,
        "output_tokens": 3492,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729048",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 3082,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729050",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1908,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729051",
      "reference_commands": 8,
      "base": {
        "F": 0.998046875,
        "commands": 8,
        "output_tokens": 2324,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729053",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729054",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.99609375,
          "commands": 6,
          "output_tokens": 68,
          "finished": true
        }
      }
    },
    {
      "id": "instances-spaceship-3729056",
      "reference_commands": 6,
      "base": {
        "F": 1.0,
        "commands": 7,
        "output_tokens": 1862,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "instances-mushroom-3729059",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 3339,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "instances-robot-3729060",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1635,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-house-3729061",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "instances-tree-3729062",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "instances-fish-3729063",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729000",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.958984375,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729001",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9443359375,
          "commands": 7,
          "output_tokens": 77,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-robot-4729002",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 2580,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-house-4729003",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.7998046875,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-tree-4729005",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.8310546875,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-fish-4729006",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9287109375,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729007",
      "reference_commands": 6,
      "base": {
        "F": 1.0,
        "commands": 7,
        "output_tokens": 3199,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.982421875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729009",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 2324,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9384765625,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-robot-4729010",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1481,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-house-4729017",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 2569,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.7939453125,
          "commands": 10,
          "output_tokens": 118,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-tree-4729018",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9599609375,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-fish-4729022",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9267578125,
          "commands": 6,
          "output_tokens": 68,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729023",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9404296875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729025",
      "reference_commands": 8,
      "base": {
        "F": 0.591796875,
        "commands": 2,
        "output_tokens": 1129,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9921875,
          "commands": 8,
          "output_tokens": 88,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-robot-4729026",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 1516,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.90234375,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-house-4729033",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.900390625,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-tree-4729034",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.833984375,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-fish-4729035",
      "reference_commands": 5,
      "base": {
        "F": 0.5576171875,
        "commands": 2,
        "output_tokens": 727,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.916015625,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729036",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9248046875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729038",
      "reference_commands": 8,
      "base": {
        "F": 0.521484375,
        "commands": 2,
        "output_tokens": 765,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9345703125,
          "commands": 7,
          "output_tokens": 77,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-robot-4729039",
      "reference_commands": 8,
      "base": {
        "F": 0.994140625,
        "commands": 7,
        "output_tokens": 1910,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-house-4729040",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.78125,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-tree-4729041",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.95703125,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-fish-4729042",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.99609375,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729045",
      "reference_commands": 6,
      "base": {
        "F": 0.9970703125,
        "commands": 6,
        "output_tokens": 2594,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9794921875,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729049",
      "reference_commands": 8,
      "base": {
        "F": 0.9912109375,
        "commands": 8,
        "output_tokens": 2639,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.7412109375,
          "commands": 7,
          "output_tokens": 77,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-robot-4729050",
      "reference_commands": 8,
      "base": {
        "F": 1.0,
        "commands": 8,
        "output_tokens": 3292,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.6455078125,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-house-4729051",
      "reference_commands": 8,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.8828125,
          "commands": 8,
          "output_tokens": 96,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-tree-4729052",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.890625,
          "commands": 5,
          "output_tokens": 61,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-fish-4729054",
      "reference_commands": 5,
      "base": {
        "F": 0.490234375,
        "commands": 2,
        "output_tokens": 495,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 1.0,
          "commands": 5,
          "output_tokens": 57,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-spaceship-4729055",
      "reference_commands": 6,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.8291015625,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "palettes_positions-mushroom-4729056",
      "reference_commands": 8,
      "base": {
        "F": 0.998046875,
        "commands": 7,
        "output_tokens": 3068,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.990234375,
          "commands": 7,
          "output_tokens": 77,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729000",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9287109375,
          "commands": 5,
          "output_tokens": 55,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729001",
      "reference_commands": 7,
      "base": {
        "F": 0.9990234375,
        "commands": 7,
        "output_tokens": 2038,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.98828125,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729002",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.994140625,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729003",
      "reference_commands": 7,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.986328125,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729004",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.931640625,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729005",
      "reference_commands": 7,
      "base": {
        "F": 0.998046875,
        "commands": 7,
        "output_tokens": 2426,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.0,
          "commands": null,
          "output_tokens": 89,
          "finished": false
        }
      }
    },
    {
      "id": "families-duck-5729006",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9384765625,
          "commands": 5,
          "output_tokens": 55,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729007",
      "reference_commands": 7,
      "base": {
        "F": 1.0,
        "commands": 7,
        "output_tokens": 2747,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9755859375,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729008",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.931640625,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729009",
      "reference_commands": 7,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 1791,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.96875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729010",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.95703125,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729011",
      "reference_commands": 7,
      "base": {
        "F": 0.998046875,
        "commands": 7,
        "output_tokens": 2552,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.98828125,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729012",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.974609375,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729013",
      "reference_commands": 7,
      "base": {
        "F": 0.9921875,
        "commands": 6,
        "output_tokens": 2245,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9794921875,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729014",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.931640625,
          "commands": 5,
          "output_tokens": 55,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729015",
      "reference_commands": 7,
      "base": {
        "F": 0.9658203125,
        "commands": 7,
        "output_tokens": 3041,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.986328125,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729016",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.931640625,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729017",
      "reference_commands": 7,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 1994,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9931640625,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729018",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9150390625,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729019",
      "reference_commands": 7,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 1744,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.8564453125,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729020",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9296875,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729021",
      "reference_commands": 7,
      "base": {
        "F": 0.7568359375,
        "commands": 7,
        "output_tokens": 1699,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9609375,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729022",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.955078125,
          "commands": 5,
          "output_tokens": 55,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729023",
      "reference_commands": 7,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 1856,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9716796875,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729024",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9248046875,
          "commands": 4,
          "output_tokens": 46,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729025",
      "reference_commands": 7,
      "base": {
        "F": 0.7607421875,
        "commands": 7,
        "output_tokens": 3390,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.9755859375,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729026",
      "reference_commands": 5,
      "base": {
        "F": 0.5283203125,
        "commands": 2,
        "output_tokens": 442,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.97265625,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729027",
      "reference_commands": 7,
      "base": {
        "F": 0.98046875,
        "commands": 7,
        "output_tokens": 2414,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.97265625,
          "commands": 7,
          "output_tokens": 85,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729028",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.96875,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729029",
      "reference_commands": 7,
      "base": {
        "F": 0.9970703125,
        "commands": 7,
        "output_tokens": 2295,
        "finished": true
      },
      "models": {
        "sft": {
          "F": 0.8505859375,
          "commands": 6,
          "output_tokens": 74,
          "finished": true
        }
      }
    },
    {
      "id": "families-duck-5729030",
      "reference_commands": 5,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.9833984375,
          "commands": 6,
          "output_tokens": 66,
          "finished": true
        }
      }
    },
    {
      "id": "families-cactus-5729031",
      "reference_commands": 7,
      "base": {
        "F": 0.0,
        "commands": null,
        "output_tokens": 4096,
        "finished": false
      },
      "models": {
        "sft": {
          "F": 0.986328125,
          "commands": 5,
          "output_tokens": 63,
          "finished": true
        }
      }
    }
  ]
}
```
