# SS Jeremiah O'Brien exhibit phone

A rotary phone aboard the ship that reaches people from the Battle of the Atlantic.
Build and wire it as in [PI.md](PI.md), but clone this fork:

```sh
git clone -b obrien-atlantic https://github.com/tjcrowley/obrien-party-line.git cellmate
cd cellmate
./scripts/pi_install.sh
sudo systemctl enable --now cellmate-pi
```

The service uses `config/obrien.toml`. Don't enable `cellmate-chisme.timer`.
To try a call from a terminal: `.venv/bin/cellmate-pi -c config/obrien.toml run --console`.

| Dial | Who answers | In-character date |
|---|---|---|
| 1, or just lift | Sparks, radio officer on the O'Brien (invented) | August 1944, Normandy runs |
| 2 | Captain "Johnny" Walker | March 1944 |
| 3 | Admiral Sir Max Horton | May 1943 |
| 4 | Captain Gilbert Roberts | February 1943 |
| 5 | Winston Churchill | May 1943 |
| 6 | Captain Hugh Mulzac | June 1943 |
| 9 | One of 2 to 6 at random | |
| 0 | Wren operator reads the directory (invented) | |

## Swapping the cast

Each folder in `casts/` is a full set of characters. On the Pi:

```sh
./scripts/cast.sh             # list them; * marks the one in use
./scripts/cast.sh theophany   # switch and restart the phone
```

The choice survives reboots. To make your own, copy a folder, edit `cast.toml`
(who is on which number, greetings, voice, in-character date), the `.md` file for
each character and `shared.md` (rules for all of them). To bench a character set
`enabled = false`.
No German characters (Darren's decision, 2026-12-23).

## Before the public uses it

- Have a historian check every file in `casts/obrien/`. It is a first draft.
- Post a sign: "These are AI portrayals. Your voice is sent to OpenAI. This phone cannot call 911."
- Call audio is sent to OpenAI and billed to the API key. Set a monthly spending limit on that project.
- The Pi Zero 2 W needs 2.4 GHz Wi-Fi at the spot where the phone sits. Test there, with the doors closed.
