# The story file

| Field | Meaning | Default |
|---|---|---|
| `style` | `dusk` `night` `morning` `storm` | `dusk` |
| `accent` | colour of glows, auras and shockwaves | `#5000fa` |
| `bpm` | beats per minute | `85` |
| `voice`, `speed` | Kokoro voice (`am_onyx`, `am_fenrir`, `am_michael`, `af_heart`, `bm_george` ...) and pace | `am_onyx`, `1.05` |
| `audio` | use your own track instead of the made voice, music and effects | none |
| `scene` | your own scene code instead of `engine/director.js` | none |
| `characters` | your own people, below | none |
| `shots` | the list of shots, in order | required |

## A shot
| Field | Meaning |
|---|---|
| `beats` | length; 1 beat is 0.71 s at 85 BPM |
| `cam` | `wide` street, `group` everyone, `close` waist up, `face`, `low` heroic, `down` from above, `over` high with the street and moon (people need `yaw: 180` and z 5 to 7) |
| `on` | who the camera and effects follow (default: first in `cast`) |
| `say` | narrated line; also the caption. Add `caption` for different words (`\n` breaks the line), `say_at` to start later than 0.12 s |
| `hit` | bass hit on the cut, 0.5 small to 1.25 huge |
| `drop` | the heavy music starts here (once) |
| `gap` | seconds of silence at the end of the shot |
| `black` | seconds of black at the end of the shot |
| `fx` | `glow` in the right hand, `aura`, `shock`, `debris`, `dark`, `moon`, `whip` |
| `sfx` | `whoosh` `riser` `steps` `rumble` `sparkle` |
| `color`, `roll`, `glowOn`, `white` | effect colour, camera tilt in degrees, who glows, white caption |
| `camera` | exact camera: `{"from": [x,y,z], "to": [x,y,z], "look": [x,y,z], "fov": 40}` |

## A person in `cast`
`who` (`renn` `sweeper` `baker` or your own), `x` (left is negative), `z` (towards the camera is positive, 4 is normal), `yaw` (0 faces the camera, 180 away, positive turns right), `pose`, `face`, `to: [x, z]` walks there, `then` / `thenFace` changes at `at` (0 to 1 through the shot), `scale`, `y`, `head: [nod, turn, tip]`, `id` (needed when the same person appears twice, as with a clone).

- **Poses:** stand run hop leap crouch land cheer yell panic point flail shrug punch guard lie sitdown sip lookup pockets blown
- **Faces:** renn `calm shut hurt out`, sweeper `calm angry`, baker `calm shut`
- People are about 4 wide with their arms: keep them 3.5 or more apart in `x`. For a punch, stand the puncher at x -2.1 with yaw 62 and the other at x 1.5.

## Your own people
```json
"characters": {
  "kade": { "base": "sweeper", "knit": "#5000fa", "pants": "#2b2a33", "boot": "#f2efe8", "skin": "#c98d5f", "hairColor": "#d9dbe6" }
}
```
`base` gives the body, hair shape, clothes and faces; the rest are colours.
